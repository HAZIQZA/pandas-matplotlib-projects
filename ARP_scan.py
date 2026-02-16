from scapy.all import Ether, ARP, srp, conf
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

conf.iface = "eth0"
start_ip = input("enter the /24 network ip : ")
threads = 30

active_hosts = []

def arp_host(i):
    ip = start_ip + str(i)

    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=ip)

    start_time = time.time()
    answered, unanswered = srp(pkt, timeout=2, verbose=0)

    if answered:
        #round trip time
        rtt = (time.time() - start_time) * 1000
        return ip, round(rtt, 2)

    return None


with ThreadPoolExecutor(max_workers=threads) as executor:
    futures = []

#thread for each 
    for i in range(1, 255):
        future = executor.submit(arp_host, i)
        futures.append(future)


    for future in as_completed(futures):
        result = future.result()
        if result:
            ip, rtt = result
            print(f"{ip} is UP - {rtt} ms")
            active_hosts.append(ip)


print("\nActive hosts:")
print(active_hosts)