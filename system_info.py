import platform
import psutil


def convert_bytes_to_gb(bytes_value):
    return bytes_value / (1024 ** 3)

def get_disk_info():
    try:
        disk_usage = psutil.disk_usage('C:\\')
    except OSError:
        disk_usage = None
    return {"usage_percent": disk_usage.percent if disk_usage else None, "total_gb": round(convert_bytes_to_gb(disk_usage.total),2) if disk_usage else None, "free_gb": round(convert_bytes_to_gb(disk_usage.free), 2) if disk_usage else None}

def get_memory_info():
    try:
        memory = psutil.virtual_memory()
        memory = {
                "memory_usage": memory.percent,
                "total_memory": round(convert_bytes_to_gb(memory.total), 2)
            }
        return memory
    except OSError:
        memory = {
            "memory_usage": None,
            "total_memory": None
        }
        return memory

def get_cpu_info():
    try:
        cpu_usage = psutil.cpu_percent(interval=1)
        return cpu_usage
    except OSError:
        return None

def get_system_info():
    memory = get_memory_info()
    sys_info = {
        "system": platform.system(),
        "release": platform.release(),
        "processor": platform.processor(),
        "machine": platform.machine(),
        "architecture": platform.architecture(),
        "cpu_usage": get_cpu_info(),
        "memory_usage": memory["memory_usage"],
        "total_memory": memory["total_memory"],
        "disk": get_disk_info()
    }
    return sys_info
