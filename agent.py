import platform
import psutil
import requests
import time
import socket
import configparser

config = configparser.ConfigParser()
config.read('config.ini')
DJANGO_SERVER = config.get('DEFAULT', 'DJANGO_SERVER', fallback='http://127.0.0.1:8000/dashboard/api/agent-data/')

def get_system_info():
    return {
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "os_version": platform.version(),
        "cpu_count": psutil.cpu_count(),
        "memory": psutil.virtual_memory().total,
        "username": socket.gethostname(),  # adjust if you want logged-in user
    }

def get_processes():
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'username']):
        try:
            processes.append(proc.info)  # Now proc.info will work
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return processes


def send_data():
    system_info = get_system_info()
    processes = get_processes()

    payload = {
        "system_info": system_info,
        "processes": processes
    }

    print("\nSending System Info...")
    try:
        response = requests.post(DJANGO_SERVER, json=payload)
        print("Response:", response.json())
    except Exception as e:
        print("Error sending data:", e)

if __name__ == "__main__":
    while True:
        send_data()
        time.sleep(10)   # send every 10 seconds
