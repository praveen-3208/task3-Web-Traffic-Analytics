
import pandas as pd

# Load website traffic dataset
df = pd.read_csv("data/website_traffic.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Calculate total page views
total_page_views = len(df)

# Calculate total sessions
total_sessions = df["session_id"].nunique()

# Calculate average session duration
session_duration = df.groupby("session_id")["duration"].sum()
average_duration = session_duration.mean()

# Calculate page views
page_views = df["page"].value_counts()

# Calculate bounce rate
session_pages = df.groupby("session_id")["page"].count()
bounce_sessions = (session_pages == 1).sum()
bounce_rate = (bounce_sessions / total_sessions) * 100

# Display results
print("\n===== WEB TRAFFIC ANALYSIS =====")

print("Total Page Views:", total_page_views)

print("Total Sessions:", total_sessions)

print("Average Session Duration:",
      round(average_duration, 2), "seconds")

print("Bounce Rate:", round(bounce_rate, 2), "%")

print("\n===== PAGE VIEW ANALYSIS =====")
print(page_views)

print("\nMost Visited Page:", page_views.idxmax())

print("\n===== SESSION DURATION =====")
print(session_duration)
