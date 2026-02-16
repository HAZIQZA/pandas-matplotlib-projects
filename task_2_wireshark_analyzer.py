import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_name = input("enter the csv file path: ")


try:
    df = pd.read_csv(file_name, sep=",", encoding="ISO-8859-1")

except Exception as e:
    print("Error reading csv file :", e)
    exit()

if "Protocol" not in df.columns:
    print("Error: No 'Protocol' column in file")
    exit()

protocols = df["Protocol"].drop_duplicates().tolist()

if protocols is None:
    print("no value at 'Protocol' column")
    exit()

num_of_protocols = []

for protocol in protocols:
    count = (df["Protocol"] == protocol).sum()
    num_of_protocols.append(int(count))
    print(f"{protocol}: {count}")

x = np.array(protocols)
y = np.array(num_of_protocols)

plt.bar(x, y, color="red")
plt.xlabel("Protocol")
plt.ylabel("Count")
plt.title("Protocol Distribution")
plt.show()
