import shutil
import subprocess
def detect_tool(command):
    return shutil.which(command)
   

def get_tool_info():
    tools = {}
    for name, command in {
        "python": "python",
        "git":"git",
        "vscode":"code"
    }.items():
        path = detect_tool(command)
        tools[name] = {
            "path": path,
            "version": get_tool_version(command) if path else None
        }
    return tools

def get_tool_version(command):
    try:
        result = subprocess.run([command, "--version"], capture_output=True, text=True,shell=(command == "code"),check=True,timeout=5)
        output = result.stdout.strip() or result.stderr.strip()
        return output.splitlines()[0] if output else None
    except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None

