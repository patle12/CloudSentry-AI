import psutil
import time

def get_cpu_usage():
    return psutil.cpu_percent(interval=2)

def detect_anomaly(cpu_usage):
    if cpu_usage >= 80:
        print("ALERT: High CPU Usage Detected!")
    else:
        print("STATUS: CPU Usage Normal")

print("CloudSentry AI - Continuous CPU Monitoring")
print("Press CTRL + C to stop monitoring")

while True:
    cpu_usage = get_cpu_usage()

    print("\nCurrent CPU Usage:", cpu_usage, "%")
    detect_anomaly(cpu_usage)

    time.sleep(3)