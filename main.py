import json
from system_info import get_system_info
from report import display_system_info, export_json

try:
    info = get_system_info()
    export_json(info)
    display_system_info(info)
except Exception as e:
    print(f"Error occurred while fetching system info: {e}")

