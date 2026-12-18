from system_info import get_system_info
from report import display_system_info, export_json, display_process_info, display_tool_info
from process_info import get_process_info, get_top_processes
from tool_info import get_tool_info
try:
    info = get_system_info()
    processes = get_process_info()
    top_memory = get_top_processes(processes, sort_by="memory")
    top_cpu = get_top_processes(processes, sort_by="cpu")
    info["processes"] = {
        "top_cpu": top_cpu,
        "top_memory": top_memory
    }
    info["tools"] = get_tool_info()

    display_system_info(info)
    display_process_info(top_cpu, top_memory)
    display_tool_info(info["tools"])
    export_json(info)
except Exception as e:
    print(f"An error occurred while gathering system information: {e}")

