mod commands;
mod sidecar;

use sidecar::SidecarManager;
use std::path::PathBuf;
use std::sync::Arc;
use tauri::Manager;

fn resolve_repo_root() -> PathBuf {
    let manifest_dir = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    manifest_dir
        .parent()
        .map(PathBuf::from)
        .unwrap_or(manifest_dir)
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .setup(|app| {
            let repo_root = resolve_repo_root();
            let taxpack_dir = std::env::var("SWIFTFILE_TAXPACK_DIR")
                .map(PathBuf::from)
                .unwrap_or_else(|_| {
                    // Incremental Tauri builds can leave removed files in the resource copy.
                    let source = repo_root.join("taxpacks");
                    if tauri::is_dev() && source.is_dir() {
                        return source;
                    }

                    let bundled = app
                        .path()
                        .resource_dir()
                        .unwrap_or_else(|_| PathBuf::from("."))
                        .join("taxpacks");
                    if bundled.is_dir() {
                        bundled
                    } else {
                        source
                    }
                });

            let engine = format!("swiftfile-engine{}", std::env::consts::EXE_SUFFIX);
            let sidecar_bin = std::env::current_exe()
                .ok()
                .map(|exe| exe.with_file_name(engine));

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
