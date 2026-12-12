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