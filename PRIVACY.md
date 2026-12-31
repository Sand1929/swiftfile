# SwiftFile Privacy Policy

**Effective Date:** December 30, 2026

SwiftFile is free, local, open-source desktop tax preparation software. Your privacy is built into the architecture of the application: **SwiftFile does not collect, store on external servers, sell, or transmit any personal, financial, tax, or usage data.**

## 1. Zero Data Collection & Offline Operation
* All document parsing, tax calculation, form filling, PDF rendering, and file encryption run strictly offline on your own computer.
* SwiftFile enforces a strict Content Security Policy (`connect-src 'none'`) and opens zero network sockets at runtime.
* SwiftFile includes **no** analytics, telemetry, crash reporting, advertising SDKs, or user accounts.

## 2. Local Files & Encryption
* **Encrypted `.swiftfile` returns:** When you choose to save a return, SwiftFile encrypts your return data locally using Argon2id key derivation and AES-256-GCM authenticated encryption with a passphrase you choose. Only non-sensitive container metadata (`tax_year`, `updated_at`, `schema_version`) is stored in the unencrypted header. SwiftFile never stores or transmits your passphrase.
* **Imported documents & exports:** Files you open, import (W-2, 1099, 1098, CSV, TXF, or filed PDF returns), or export (filled PDFs and offline HTML portal guides) remain strictly on your device in the locations you select via native operating system file dialogs.
* **Temporary files:** In-memory PDF previews and comparisons are cleared when you open another return or close the app.

## 3. Third-Party Services & Government Agencies
* SwiftFile does not connect to the IRS, any state revenue agency, any financial institution, or any third-party service.
* SwiftFile is independent software and is not affiliated with, endorsed by, or an official product of the IRS or any federal or state government agency.

## 4. Children's Privacy
* SwiftFile does not collect data from anyone, including children under 13.

## 5. Changes & Contact
* Any updates to this policy will be published at:
  `https://swiftfiletax.org/privacy`
* Questions or privacy reports can be filed via GitHub Issues:
  `https://github.com/Sand1929/swiftfile/issues`
