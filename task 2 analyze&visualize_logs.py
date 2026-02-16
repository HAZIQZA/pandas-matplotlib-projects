import re
import matplotlib.pyplot as plt
from collections import Counter

logfile = "access2.l0g"                                     #number of each error codes 

status_codes = []

# Regex
pattern = r'"\s(\d{3})\s'

try:
    with open(logfile, "r") as f:
        for line in f:
            match = re.search(pattern, line)
            if match: 
                status = match.group(1)
                status_codes.append(status)

except Exception as er:
    print(f"input file Error: {er}")

#object type dictionary
counts = Counter(status_codes)

print("Status code counts:")
print(counts)

plt.bar(counts.keys(), counts.values(),color="green")
plt.title("HTTP Status Codes Frequency")
plt.xlabel("HTTP Status Codes")
plt.ylabel("Number of Requests")
plt.show()
