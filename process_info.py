
import psutil
import time


def get_process_info():
    process_info_list = []
    processes = []

    # First pass: initialise CPU measurements
    for process in psutil.process_iter():
        try:
            if process.pid == 0:
                continue
            process.cpu_percent(None)
            processes.append(process)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    # Wait for CPU measurements
    time.sleep(1)

    # Second pass: collect process information
    for process in processes:
        try:
            process_info = {
                "pid": process.pid,
                "name": process.name(),
                "username": process.username(),
                "memory_usage_mb": round(
                    process.memory_info().rss / (1024 ** 2), 2
                ),
                "cpu_usage": process.cpu_percent(None)
            }

            process_info_list.append(process_info)

        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    return process_info_list


def get_top_processes(process_info_list, sort_by):
    if sort_by == "memory":
        sorted_processes = sorted(
            process_info_list,
            key=lambda x: x['memory_usage_mb'],
            reverse=True
        )

    elif sort_by == "cpu":
        sorted_processes = sorted(
            process_info_list,
            key=lambda x: x['cpu_usage'],
            reverse=True
        )

    else:
        raise ValueError("Invalid sort_by value. Use 'memory' or 'cpu'.")

    return sorted_processes[:10]