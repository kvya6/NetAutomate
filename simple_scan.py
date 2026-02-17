import time
import os
import pandas as pd
from scapy.all import ARP, Ether, srp, ICMP, IP, sr1, TCP

def scan(ip_range):
    """Discovery: Finds devices using ARP."""
    print(f"[*] Scanning {ip_range}...")
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp
    result = srp(packet, timeout=2, verbose=False)[0]
    
    devices = []
    for sent, received in result:
        devices.append({'ip': received.psrc, 'mac': received.hwsrc})
    return devices

def get_latency(ip):
    """Performance: Measures network response time."""
    p = IP(dst=ip)/ICMP()
    start = time.time()
    reply = sr1(p, timeout=1, verbose=False)
    end = time.time()
    
    if reply:
        return f"{(end - start) * 1000:.2f}ms"
    return "Timeout"

def check_ports(ip):
    """Security: Checks for common open ports."""
    open_ports = []
    for port in [80, 443, 22]:
        syn_pkt = IP(dst=ip)/TCP(dport=port, flags="S")
        response = sr1(syn_pkt, timeout=0.5, verbose=False)
        if response and response.haslayer(TCP) and response.getlayer(TCP).flags == 0x12:
            open_ports.append(str(port))
    return ", ".join(open_ports) if open_ports else "None"

if __name__ == "__main__":
    target_ip = "172.20.10.0/28" 
    found_devices = scan(target_ip)
    
    print("\nNetAutomate - Network Report")
    print(f"{'IP Address':<15} {'MAC Address':<20} {'Latency':<10} {'Open Ports'}")
    print("-" * 65)
    
    report_data = []
    for dev in found_devices:
        if dev['ip'].endswith('.0') or dev['ip'].endswith('.15'):
            continue
            
        latency = get_latency(dev['ip'])
        ports = check_ports(dev['ip'])
        print(f"{dev['ip']:<15} {dev['mac']:<20} {latency:<10} {ports}")
        
        report_data.append({
            "IP Address": dev['ip'],
            "MAC Address": dev['mac'],
            "Latency": latency,
            "Open Ports": ports
        })

    # Ensure the reports folder exists
    if not os.path.exists('reports'):
        os.makedirs('reports')

    # Convert to DataFrame and save
    df = pd.DataFrame(report_data)
    df.to_csv("reports/network_report.csv", index=False)
    print("\n[!] Report saved to reports/network_report.csv")