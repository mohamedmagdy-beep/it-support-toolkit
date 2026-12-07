import socket, subprocess, platform
def ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    result = subprocess.run(["ping", param, "1", host], capture_output=True, text=True)
    return "Online" if result.returncode == 0 else "Offline"

print("Google:", ping("8.8.8.8"))
print("Router:", ping("192.168.1.1"))
print("Your IP:", socket.gethostbyname(socket.gethostname()))
