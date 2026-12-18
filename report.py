import json 

def display_system_info(info):
    print("System Information:")
    print(f"Operating System: {info['system']} {info['release']}")
    print(f"CPU Usage: {info['cpu_usage']}%")
    print(f"Memory Usage: {info['memory_usage']}%")
    print(f"Total Memory: {info['total_memory']} GB")
    print("Disk Information:")
    print(f"Disk Usage: {info['disk']['usage_percent']}%")
    print(f"Total Disk Space: {info['disk']['total_gb']} GB")
    print(f"Free Disk Space: {info['disk']['free_gb']} GB")

def export_json(info):
    try:
        with open("system_report.json", "w") as file:
            json.dump(info, file, indent=4)
    except OSError as e:
        print(f"Error occurred while writing to file: {e}")

def display_process_info(top_cpu, top_memory):
    print("\n========== TOP 10 CPU PROCESSES ==========")
    print(f"{'PID':<10}{'NAME':<25}{'CPU %':<12}{'MEMORY MB':<12}")

    for process in top_cpu:
        print(
            f"{process['pid']:<10}"
            f"{process['name']:<25}"
            f"{process['cpu_usage']:<12.2f}"
            f"{process['memory_usage_mb']:<12.2f}"
        )

    print("\n========== TOP 10 MEMORY PROCESSES ==========")
    print(f"{'PID':<10}{'NAME':<25}{'CPU %':<12}{'MEMORY MB':<12}")

    for process in top_memory:
        print(
            f"{process['pid']:<10}"
            f"{process['name']:<25}"
            f"{process['cpu_usage']:<12.2f}"
            f"{process['memory_usage_mb']:<12.2f}"
        )

def display_tool_info(tools):
    print("\n========== TOOL INFORMATION ==========")
    for tool, info in tools.items():
        print(f"{tool}:")
        print(f"  Path: {info['path']}")
        print(f"  Version: {info['version'] or 'Not detected'}")