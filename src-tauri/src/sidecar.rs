use serde_json::{json, Value};
use std::io::{BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::{Child, ChildStdin, ChildStdout, Command, Stdio};
use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::Mutex;

struct SidecarProcess {
    child: Child,
    stdin: ChildStdin,
    stdout: BufReader<ChildStdout>,
}

pub struct SidecarManager {
    process: Mutex<Option<SidecarProcess>>,
    next_id: AtomicU64,
    taxpack_dir: PathBuf,
    sidecar_bin: Option<PathBuf>,
    #[cfg_attr(not(debug_assertions), allow(dead_code))]
    repo_root: Option<PathBuf>,
}

impl SidecarManager {
    pub fn new(
        taxpack_dir: PathBuf,
        sidecar_bin: Option<PathBuf>,
        repo_root: Option<PathBuf>,
    ) -> Self {
        Self {
            process: Mutex::new(None),
            next_id: AtomicU64::new(1),
            taxpack_dir,
            sidecar_bin,
            repo_root,
        }
    }

    #[cfg(debug_assertions)]
    fn resolve_dev_python(&self) -> PathBuf {
        if let Ok(explicit) = std::env::var("SWIFTFILE_PYTHON") {
            if !explicit.trim().is_empty() {
                return PathBuf::from(explicit);
            }
        }
        if let Ok(venv) = std::env::var("VIRTUAL_ENV") {
            let venv_dir = PathBuf::from(venv);
            for rel in ["bin/python3", "bin/python", "Scripts/python.exe"] {
                let cand = venv_dir.join(rel);
                if cand.is_file() {
                    return cand;
                }
            }
        }
        if let Some(repo_root) = &self.repo_root {
            for rel in [
                ".venv/bin/python3",
                ".venv/bin/python",
                ".venv/Scripts/python.exe",
            ] {
                let cand = repo_root.join(rel);
                if cand.is_file() {
                    return cand;
                }
            }
        }
        PathBuf::from("python3")
    }

    #[cfg(debug_assertions)]
    fn python_dev_command(&self) -> Result<Command, String> {
        let repo_root = self
            .repo_root
            .as_ref()
            .ok_or_else(|| "Development repository root not available".to_string())?;
        let python = self.resolve_dev_python();
        let src_dir = repo_root.join("src");
        let mut cmd = Command::new(python);
        cmd.args(["-m", "swiftfile.rpc"]);
        cmd.env("PYTHONPATH", src_dir);
        Ok(cmd)
    }

    #[cfg(not(debug_assertions))]
    fn python_dev_command(&self) -> Result<Command, String> {
        Err("Bundled SwiftFile calculation engine was not found.".to_string())
    }

    fn spawn(&self) -> Result<SidecarProcess, String> {
        let mut cmd = if let Some(bin) = &self.sidecar_bin {
            if bin.is_file() {
                Command::new(bin)
            } else {
                self.python_dev_command()?
            }
        } else {
            self.python_dev_command()?
        };

        if self.taxpack_dir.is_dir() {
            cmd.env("SWIFTFILE_TAXPACK_DIR", &self.taxpack_dir);
        }

        #[cfg(windows)]
        {
            use std::os::windows::process::CommandExt;
            // The engine uses pipes for JSON-RPC and needs no console window.
            cmd.creation_flags(0x08000000); // CREATE_NO_WINDOW
        }

        let mut child = cmd
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::inherit())
            .spawn()
            .map_err(|e| format!("Failed to launch SwiftFile calculation engine: {e}"))?;

        let stdin = child
            .stdin
            .take()
            .ok_or_else(|| "Failed to attach sidecar stdin".to_string())?;
        let stdout = child
            .stdout
            .take()
            .ok_or_else(|| "Failed to attach sidecar stdout".to_string())?;

        Ok(SidecarProcess {
            child,
            stdin,
            stdout: BufReader::new(stdout),
        })
    }

    pub fn restart(&self) -> Result<(), String> {
        let mut guard = self
            .process
            .lock()
            .map_err(|_| "Sidecar lock poisoned".to_string())?;
        if let Some(mut proc) = guard.take() {
            let _ = proc.child.kill();
            let _ = proc.child.wait();
        }
        *guard = Some(self.spawn()?);
        Ok(())
    }

    pub fn call(&self, method: &str, params: Value) -> Result<Value, String> {
        let mut guard = self
            .process
            .lock()
            .map_err(|_| "Sidecar lock poisoned".to_string())?;

        if guard.is_none() {
            *guard = Some(self.spawn()?);
        }

        let req_id = self.next_id.fetch_add(1, Ordering::SeqCst);
        let payload = json!({
            "jsonrpc": "2.0",
            "id": req_id,
            "method": method,
            "params": params,
        });

        let serialized = serde_json::to_string(&payload)
            .map_err(|e| format!("Failed to serialize JSON-RPC request: {e}"))?;

        let proc = guard.as_mut().expect("sidecar initialized");
        if let Err(err) = writeln!(proc.stdin, "{serialized}").and_then(|_| proc.stdin.flush()) {
            *guard = None;
            return Err(format!("Failed writing to sidecar stdin: {err}"));
        }

        let mut line = String::new();
        match proc.stdout.read_line(&mut line) {
            Ok(0) => {
                *guard = None;
                return Err("SwiftFile Python sidecar closed stdout unexpectedly".to_string());
            }
            Ok(_) => {}
            Err(err) => {
                *guard = None;
                return Err(format!("Failed reading sidecar stdout: {err}"));
            }
        }

        let resp: Value = serde_json::from_str(&line)
            .map_err(|e| format!("Invalid JSON-RPC response from sidecar: {e}"))?;

        if let Some(err_obj) = resp.get("error") {
            let msg = err_obj
                .get("message")
                .and_then(|m| m.as_str())
                .unwrap_or("Unknown sidecar error");
            return Err(msg.to_string());
        }

        Ok(resp.get("result").cloned().unwrap_or(Value::Null))
    }

    pub fn shutdown(&self) {
        if let Ok(mut guard) = self.process.lock() {
            if let Some(mut proc) = guard.take() {
                let _ = proc.child.kill();
                let _ = proc.child.wait();
            }
        }
    }
}

impl Drop for SidecarManager {
    fn drop(&mut self) {
        self.shutdown();
    }
}
