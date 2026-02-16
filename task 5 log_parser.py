failed_ips = {}

try:
    with open("access2.l0g", "r") as file:
        for line in file:
            parts = line.split()
            
            if len(parts) < 9:
                continue

            ip = parts[0]
            timestamp = parts[3] + " " + parts[4]
            status = parts[8]

            print("IP:", ip, "Time:", timestamp, "Status:", status)

            if status in ["401", "403", "404", "429"]:
                if ip in failed_ips:
                    failed_ips[ip] += 1
                else:
                    failed_ips[ip] = 1

except FileNotFoundError:
    print("Error: The file 'access2.log' was not found.")
except PermissionError:
    print("Error: You don't have permission to read the file.")
except Exception as error:
    print(f"An unexpected error occurred: {error}")

print("\nSuspicious IPs:")

#keys and values togather
for ip, count in failed_ips.items():
    if count >= 2:
        print(ip, "->", count, "failed attempts")
