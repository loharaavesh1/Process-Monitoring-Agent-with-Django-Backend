from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import System
import psutil, platform, socket, getpass
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from django.views.decorators.http import require_POST

@csrf_exempt   # disable CSRF for API POST
@require_POST
def agent_data(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
        system_info = data.get("system_info", {})
        processes = data.get("processes", [])

        # Save or update system in DB
        system, created = System.objects.update_or_create(
            hostname=system_info.get("hostname"),
            defaults={
                "username": system_info.get("username", "unknown"),
                "ip_address": request.META.get("REMOTE_ADDR"),
            },
        )

        # (Optional) You can store processes in DB if needed
        # For now just return acknowledgement
        return JsonResponse({"status": "success", "system_id": system.id, "process_count": len(processes)})

    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=400)


def dashboard(request):
    systems = System.objects.all()

    # ensure local system is always added
    local_username = getpass.getuser()
    local_hostname = socket.gethostname()
    local_ip = socket.gethostbyname(local_hostname)

    if not System.objects.filter(username=local_username).exists():
        System.objects.create(username=local_username, hostname=local_hostname, ip_address=local_ip)

    systems = System.objects.all()
    return render(request, "dashboard.html", {"systems": systems})

def systems_list(request):
    systems = System.objects.values("id", "username", "hostname", "ip_address")
    return JsonResponse({"systems": list(systems)})

def system_info(request, system_id):
    system = get_object_or_404(System, id=system_id)
    info = {
        "username": system.username,
        "hostname": system.hostname,
        "ip_address": system.ip_address,
        "os": platform.system(),
        "os_version": platform.version(),
        "processor": platform.processor(),
    }
    return JsonResponse(info)

def system_processes(request, system_id):
    """
    Returns hierarchical process tree with CPU% and Memory% usage.
    """
    all_procs = {}
    for proc in psutil.process_iter(attrs=["pid", "name", "username", "ppid", "cpu_percent", "memory_percent"]):
        try:
            info = proc.info
            info["children"] = []
            all_procs[proc.info["pid"]] = info
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Build hierarchy
    process_tree = []
    for pid, info in all_procs.items():
        ppid = info["ppid"]
        if ppid in all_procs:
            all_procs[ppid]["children"].append(info)
        else:
            process_tree.append(info)

    return JsonResponse({"processes": process_tree})
