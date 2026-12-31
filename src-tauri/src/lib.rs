mod commands;
mod sidecar;

use sidecar::SidecarManager;
use std::path::PathBuf;
use std::sync::Arc;
use tauri::Manager;

#[cfg(debug_assertions)]
fn resolve_dev_repo_root() -> Option<PathBuf> {
    let manifest_dir = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    Some(
        manifest_dir
            .parent()
            .map(PathBuf::from)
            .unwrap_or(manifest_dir),
    )
}

#[cfg(not(debug_assertions))]
fn resolve_dev_repo_root() -> Option<PathBuf> {
    None
}

fn resolve_sidecar_bin(resource_dir: Option<&PathBuf>) -> Option<PathBuf> {
    let engine_name = format!("swiftfile-engine{}", std::env::consts::EXE_SUFFIX);
    let mut candidates = Vec::new();
    if let Ok(exe) = std::env::current_exe() {
        if let Some(exe_dir) = exe.parent() {
            // Mac App Store places nested helper executables in Contents/Helpers/engine/.
            if let Some(contents_dir) = exe_dir.parent() {
                candidates.push(contents_dir.join("Helpers").join("engine").join(&engine_name));
            }
            candidates.push(exe_dir.join("engine").join(&engine_name));
            candidates.push(exe_dir.join(&engine_name));
        }
    }
    if let Some(res_dir) = resource_dir {
        candidates.push(res_dir.join("engine").join(&engine_name));
    }
    candidates.into_iter().find(|p| p.is_file())
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .setup(|app| {
            let repo_root = resolve_dev_repo_root();
            let resource_dir = app.path().resource_dir().ok();

            let taxpack_dir = if cfg!(debug_assertions) {
                std::env::var("SWIFTFILE_TAXPACK_DIR")
                    .map(PathBuf::from)
                    .unwrap_or_else(|_| {
                        if let Some(root) = &repo_root {
                            let source = root.join("taxpacks");
                            if source.is_dir() {
                                return source;
                            }
                        }
                        resource_dir
                            .as_ref()
                            .map(|d| d.join("taxpacks"))
                            .unwrap_or_else(|| PathBuf::from("taxpacks"))
                    })
            } else {
                resource_dir
                    .as_ref()
                    .map(|d| d.join("taxpacks"))
                    .unwrap_or_else(|| PathBuf::from("taxpacks"))
            };

            let sidecar_bin = resolve_sidecar_bin(resource_dir.as_ref());

            app.manage(Arc::new(SidecarManager::new(
                taxpack_dir,
                sidecar_bin,
                repo_root,
            )));
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            commands::rpc_call,
            commands::restart_sidecar
        ])
        .run(tauri::generate_context!())
        .expect("error while running SwiftFile desktop application");
}
