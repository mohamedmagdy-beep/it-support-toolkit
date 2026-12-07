import platform, psutil
print("OS:", platform.system(), platform.release())
print("Processor:", platform.processor())
print("RAM:", round(psutil.virtual_memory().total / (1024**3), 2), "GB")
print("Disk Usage:", psutil.disk_usage('/').percent, "%")
print("CPU Usage:", psutil.cpu_percent(), "%")
