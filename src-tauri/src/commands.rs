use crate::sidecar::SidecarManager;
use serde_json::Value;
use std::sync::Arc;
use tauri::State;

#[tauri::command]
pub async fn rpc_call(
    state: State<'_, Arc<SidecarManager>>,
    method: String,
    params: Value,
) -> Result<Value, String> {
    let sidecar = Arc::clone(state.inner());
    tauri::async_runtime::spawn_blocking(move || sidecar.call(&method, params))
        .await
        .map_err(|e| format!("Sidecar worker task failed: {e}"))?
}

#[tauri::command]
pub async fn restart_sidecar(state: State<'_, Arc<SidecarManager>>) -> Result<(), String> {
    let sidecar = Arc::clone(state.inner());
    tauri::async_runtime::spawn_blocking(move || sidecar.restart())
        .await
        .map_err(|e| format!("Sidecar restart task failed: {e}"))?
}
