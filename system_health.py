import psutil

# Check CPU usage
cpu = psutil.cpu_percent(interval=1)

# Check memory usage
memory = psutil.virtual_memory().percent

# Check disk usage
disk = psutil.disk_usage("/").percent

# Display results
print("System Health Report")
print("--------------------")

print("CPU Usage:", cpu, "%")
print("Memory Usage:", memory, "%")
print("Disk Usage:", disk, "%")

# Check system status
if cpu > 80 or memory > 80 or disk > 80:
    print("Status: WARNING")
else:
    print("Status: HEALTHY")
