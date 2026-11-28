
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/website_traffic.csv")

# Create charts folder
import os
os.makedirs("charts", exist_ok=True)

# 1. Page Views Chart
page_views = df["page"].value_counts()

plt.figure(figsize=(8, 5))
page_views.plot(kind="bar")
plt.title("Website Page Views")
plt.xlabel("Website Pages")
plt.ylabel("Number of Views")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/page_views.png")
plt.show()

# 2. Session Duration Chart
session_duration = df.groupby("session_id")["duration"].sum()

plt.figure(figsize=(10, 5))
session_duration.plot(kind="bar")
plt.title("Session Duration Analysis")
plt.xlabel("Session ID")
plt.ylabel("Duration (Seconds)")
plt.tight_layout()
plt.savefig("charts/session_duration.png")
plt.show()

# 3. Device Analysis
device_count = df["device"].value_counts()

plt.figure(figsize=(6, 6))
device_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Visitors by Device")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/device_analysis.png")
plt.show()

print("All three charts created successfully!")
