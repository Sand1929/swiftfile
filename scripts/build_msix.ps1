# Build a Windows MSIX package for Microsoft Store submission (or local sideload testing).
#
# Usage:
#   .\scripts\build_msix.ps1                    # Full build + pack unsigned .msix for Partner Center
#   .\scripts\build_msix.ps1 -SkipBuild         # Pack using already-built release artifacts (CI)
#   .\scripts\build_msix.ps1 -SignTestCert      # Also self-sign with a local test cert for sideloading
#
# Override identity values via parameters or MSIX_IDENTITY_NAME / MSIX_PUBLISHER /
# MSIX_PUBLISHER_DISPLAY_NAME environment variables to match your Partner Center reservation.

param(
    [string]$IdentityName = $(if ($env:MSIX_IDENTITY_NAME) { $env:MSIX_IDENTITY_NAME } else { "org.swiftfiletax.desktop" }),
    [string]$Publisher = $(if ($env:MSIX_PUBLISHER) { $env:MSIX_PUBLISHER } else { "CN=Sand1929" }),
    [string]$PublisherDisplayName = $(if ($env:MSIX_PUBLISHER_DISPLAY_NAME) { $env:MSIX_PUBLISHER_DISPLAY_NAME } else { "Sand1929" }),
    [ValidateSet("x64", "arm64")]
    [string]$Arch = "x64",
    [switch]$SkipBuild,
    [switch]$SignTestCert
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $RepoRoot

function Find-WindowsKitTool {
    param([Parameter(Mandatory)][string]$ToolName)
    $fromPath = Get-Command $ToolName -ErrorAction SilentlyContinue
    if ($fromPath) {
        return $fromPath.Source
    }
    $kitsRoot = Join-Path ${env:ProgramFiles(x86)} "Windows Kits\10\bin"
    if (Test-Path $kitsRoot) {
        $match = Get-ChildItem -Path $kitsRoot -Directory |
            Sort-Object Name -Descending |
            ForEach-Object { Join-Path $_.FullName "x64\$ToolName" } |
            Where-Object { Test-Path $_ } |
            Select-Object -First 1
        if ($match) {
            return [string]$match
        }
    }
    throw "Could not find Windows SDK tool '$ToolName'. Install the Windows 10/11 SDK."
}

function Escape-XmlAttr {
    param([string]$Value)
    return [System.Security.SecurityElement]::Escape($Value)
}

if (-not $SkipBuild) {
    npm --prefix ui ci --no-audit --no-fund
    if ($LASTEXITCODE -ne 0) { throw "npm ci failed" }

    python scripts/build_sidecar.py
    if ($LASTEXITCODE -ne 0) { throw "build_sidecar.py failed" }

    python -m scripts.release_notices
    if ($LASTEXITCODE -ne 0) { throw "release_notices.py failed" }

    npx --yes --package=@tauri-apps/cli@2.13.1 tauri build --ci --no-bundle --no-sign `
        --config src-tauri/tauri.release.conf.json -- --locked
    if ($LASTEXITCODE -ne 0) { throw "tauri build failed" }
}

$tauriConf = Get-Content -Raw (Join-Path $RepoRoot "src-tauri\tauri.conf.json") | ConvertFrom-Json
$semver = [string]$tauriConf.version
if ($semver -notmatch '^\d+\.\d+\.\d+$') {
    throw "Expected 3-part semver in tauri.conf.json, got '$semver'"
}
# Microsoft Store requires a 4-part version with the 4th segment set to 0.
$msixVersion = "$semver.0"

$desktopExe = Join-Path $RepoRoot "src-tauri\target\release\swiftfile-desktop.exe"
$sidecarDir = Join-Path $RepoRoot "src-tauri\sidecar\swiftfile-engine"
$taxpacksDir = Join-Path $RepoRoot "taxpacks"
$licenseFile = Join-Path $RepoRoot "LICENSE"
$noticesFile = Join-Path $RepoRoot "dist\THIRD-PARTY-NOTICES.txt"
$manifestTemplate = Join-Path $RepoRoot "src-tauri\msix\AppxManifest.xml.in"
$iconsDir = Join-Path $RepoRoot "src-tauri\icons"

foreach ($required in @(
    $desktopExe,
    (Join-Path $sidecarDir "swiftfile-engine.exe"),
    (Join-Path $sidecarDir "_internal"),
    $taxpacksDir,
    $licenseFile,
    $noticesFile,
    $manifestTemplate
)) {
    if (-not (Test-Path $required)) {
        throw "Required MSIX input missing: $required"
    }
}

$makeAppx = Find-WindowsKitTool "makeappx.exe"
$stageDir = Join-Path ([System.IO.Path]::GetTempPath()) ("swiftfile-msix-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $stageDir | Out-Null

try {
    $assetsDir = Join-Path $stageDir "Assets"
    New-Item -ItemType Directory -Path $assetsDir | Out-Null

    $tileAssets = @(
        "StoreLogo.png",
        "Square44x44Logo.png",
        "Square71x71Logo.png",
        "Square150x150Logo.png",
        "Wide310x150Logo.png",
        "Square310x310Logo.png"
    )
    foreach ($asset in $tileAssets) {
        $srcAsset = Join-Path $iconsDir $asset
        if (-not (Test-Path $srcAsset)) {
            throw "Missing required MSIX tile asset: $srcAsset"
        }
        Copy-Item -Path $srcAsset -Destination (Join-Path $assetsDir $asset)
    }

    Copy-Item -Path $desktopExe -Destination (Join-Path $stageDir "swiftfile-desktop.exe")
    Copy-Item -Path $sidecarDir -Destination (Join-Path $stageDir "engine") -Recurse
    Copy-Item -Path $taxpacksDir -Destination (Join-Path $stageDir "taxpacks") -Recurse
    Copy-Item -Path $licenseFile -Destination (Join-Path $stageDir "LICENSE")
    Copy-Item -Path $noticesFile -Destination (Join-Path $stageDir "THIRD-PARTY-NOTICES.txt")

    $manifestXml = Get-Content -Raw -Encoding UTF8 $manifestTemplate
    $manifestXml = $manifestXml.Replace("{{IDENTITY_NAME}}", (Escape-XmlAttr $IdentityName))
    $manifestXml = $manifestXml.Replace("{{PUBLISHER}}", (Escape-XmlAttr $Publisher))
    $manifestXml = $manifestXml.Replace("{{PUBLISHER_DISPLAY_NAME}}", (Escape-XmlAttr $PublisherDisplayName))
    $manifestXml = $manifestXml.Replace("{{VERSION}}", (Escape-XmlAttr $msixVersion))
    $manifestXml = $manifestXml.Replace("{{ARCH}}", (Escape-XmlAttr $Arch))

    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText((Join-Path $stageDir "AppxManifest.xml"), $manifestXml, $utf8NoBom)

    $distDir = Join-Path $RepoRoot "dist"
    New-Item -ItemType Directory -Path $distDir -Force | Out-Null
    $outMsix = Join-Path $distDir "SwiftFile_${semver}_windows_${Arch}.msix"

    & $makeAppx pack /v /o /d $stageDir /p $outMsix
    if ($LASTEXITCODE -ne 0) {
        throw "makeappx.exe pack failed with exit code $LASTEXITCODE"
    }

    if ($SignTestCert) {
        $signTool = Find-WindowsKitTool "signtool.exe"
        $cert = Get-ChildItem Cert:\CurrentUser\My |
            Where-Object { $_.Subject -eq $Publisher -and $_.HasPrivateKey } |
            Select-Object -First 1
        if (-not $cert) {
            $cert = New-SelfSignedCertificate `
                -Type Custom `
                -Subject $Publisher `
                -KeyUsage DigitalSignature `
                -FriendlyName "SwiftFile MSIX Dev Test Cert" `
                -CertStoreLocation "Cert:\CurrentUser\My" `
                -TextExtension @("2.5.29.37={text}1.3.6.1.5.5.7.3.3", "2.5.29.19={text}")
        }
        & $signTool sign /fd SHA256 /sha1 $cert.Thumbprint $outMsix
        if ($LASTEXITCODE -ne 0) {
            throw "signtool.exe failed with exit code $LASTEXITCODE"
        }
        Write-Host "Self-signed MSIX for local sideload testing with thumbprint $($cert.Thumbprint)"
    }

    Write-Host "Built MSIX package: $outMsix"
}
finally {
    if (Test-Path $stageDir) {
        Remove-Item -Path $stageDir -Recurse -Force
    }
}
