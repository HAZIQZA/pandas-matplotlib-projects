import pandas as pd
import matplotlib.pyplot as plt

logfile = "access2.l0g"

data = []

try:
    with open(logfile, "r") as file:
        for line in file:
            parts = line.split()

            if len(parts) < 9:
                continue

            ip = parts[0]
            timestamp = parts[3] + " " + parts[4]
            status = parts[8]

            data.append([ip, timestamp, status])

except Exception as error:
    print(f"Input file error: {error}")

df = pd.DataFrame(data, columns=["ip", "timestamp", "status"])

df = df.drop_duplicates()
df = df[df["status"].notna()]

failed = df[df["status"].isin(["401", "403", "404", "429", "500"])]

ip_counts = failed["ip"].value_counts()

#to convert dataframe directly to graph
ip_counts.plot(kind="bar")
plt.title("Failed Attempts per IP")
plt.xlabel("IP Address")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
