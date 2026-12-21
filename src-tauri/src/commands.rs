use crate::sidecar::SidecarManager;
use serde_json::Value;
use tauri::State;

#[tauri::command]
pub fn rpc_call(
    state: State<'_, SidecarManager>,
    method: String,
    params: Value,
) -> Result<Value, String> {
    state.call(&method, params)
}

#[tauri::command]
pub fn restart_sidecar(state: State<'_, SidecarManager>) -> Result<(), String> {
    state.restart()
}
