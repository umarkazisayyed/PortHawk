import socket
import threading
from datetime import datetime

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    111: "RPCBIND",
    139: "NetBIOS",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    5900: "VNC",
    8080: "HTTP-Proxy"
}

results = []

target = input("Enter Target IP: ")
print("1. Quick Scan (Common Ports)")
print("2. Full Scan (Ports 1 to 1024)")
choice = input("Choose 1 or 2: ")

if choice == "2":
    ports = range(1, 1025)
else:
    ports = common_ports.keys()

print("----------------------------------------")
print("Scanning target:", target)
start_time = datetime.now()
print("Time started:", start_time)
print("----------------------------------------")

def check_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    # 0 means port is open
    if s.connect_ex((target, port)) == 0:
        service = common_ports.get(port, "Unknown")
        
        # grab service version banner
        try:
            if port == 80 or port == 8080:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
            banner = s.recv(1024).decode(errors="ignore").strip()
            banner = banner.splitlines()[0]
        except:
            banner = "No banner"
            
        line = f"Port {port} is OPEN ({service}) - Banner: {banner}"
        print(line)
        results.append(line)
        
    s.close()

# start threads to scan fast
threads = []
for port in ports:
    t = threading.Thread(target=check_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("----------------------------------------")
print("Scan finished! Total open ports:", len(results))

# save output to txt file
file_name = "PortHawk_Report.txt"
file = open(file_name, "w")
file.write("PortHawk Scan Report\n")
file.write("Target IP: " + target + "\n")
file.write("Scan Time: " + str(start_time) + "\n")
file.write("----------------------------------------\n")

for item in results:
    file.write(item + "\n")

file.close()
print("Saved report to", file_name)
