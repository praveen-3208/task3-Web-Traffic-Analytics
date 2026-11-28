
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Web Traffic Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Web Traffic Analytics Dashboard")
st.markdown("### Website User Behaviour Analysis")

# Load dataset
df = pd.read_csv("data/website_traffic.csv")

# Data cleaning
df["duration"] = pd.to_numeric(df["duration"], errors="coerce").fillna(0)

# Sidebar
st.sidebar.title("Dashboard Filters")

devices = st.sidebar.multiselect(
    "Select Device",
    df["device"].dropna().unique(),
    default=df["device"].dropna().unique()
)

filtered_df = df[df["device"].isin(devices)]

# Metrics
total_views = len(filtered_df)
total_sessions = filtered_df["session_id"].nunique()
avg_duration = filtered_df["duration"].mean()

session_pages = filtered_df.groupby("session_id")["page"].count()
bounce_rate = (session_pages.eq(1).mean() * 100) if len(session_pages) else 0

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Page Views", total_views)
col2.metric("Total Sessions", total_sessions)
col3.metric("Avg Duration", f"{avg_duration:.2f}")
col4.metric("Bounce Rate", f"{bounce_rate:.2f}%")

st.divider()

# Page views chart
st.subheader("📈 Page Views Analysis")

page_views = filtered_df["page"].value_counts()

fig, ax = plt.subplots()
page_views.plot(kind="bar", ax=ax)
ax.set_xlabel("Page")
ax.set_ylabel("Views")
ax.set_title("Page-wise Views")
plt.xticks(rotation=45)

st.pyplot(fig)
plt.close(fig)

# Device analysis
st.subheader("📱 Device Analysis")

device_counts = filtered_df["device"].value_counts()

fig, ax = plt.subplots()
device_counts.plot(kind="pie", autopct="%1.1f%%", ax=ax)
ax.set_ylabel("")
st.pyplot(fig)
plt.close(fig)

# Session duration
st.subheader("⏱️ Session Duration Analysis")

fig, ax = plt.subplots()
filtered_df.groupby("session_id")["duration"].sum().plot(
    kind="bar", ax=ax
)
ax.set_xlabel("Session ID")
ax.set_ylabel("Duration")
ax.set_title("Session-wise Duration")
plt.xticks(rotation=45)

st.pyplot(fig)
plt.close(fig)

# Data table
st.subheader("📋 Website Traffic Data")
st.dataframe(filtered_df, use_container_width=True)


# User Journey Analysis
st.divider()

st.header("🧭 User Journey Analysis")

st.write("Explore the pages visited by each user session.")

journey = (
    filtered_df.groupby("session_id")["page"]
    .apply(lambda pages: " → ".join(pages.astype(str)))
    .reset_index(name="User Journey")
)

st.dataframe(journey, use_container_width=True)

# Most common journey
st.subheader("Most Common User Journeys")

journey_counts = journey["User Journey"].value_counts().head(10)

st.bar_chart(journey_counts)


# Drop-off Point Analysis
st.divider()

st.header("🚪 Drop-off Point Analysis")

st.write(
    "Identify the last page visited by users in each session."
)

# Find the last visited page in every session
last_pages = (
    filtered_df.groupby("session_id", sort=False)
    .tail(1)
)

# Count session exits on each page
dropoff = last_pages["page"].value_counts()

dropoff_df = dropoff.reset_index()
dropoff_df.columns = ["Page", "Drop-off Sessions"]

st.subheader("Page-wise Drop-off Sessions")

st.dataframe(dropoff_df, use_container_width=True)

# Drop-off chart
st.subheader("Drop-off Visualization")

st.bar_chart(dropoff_df.set_index("Page"))

# Highest drop-off page
if not dropoff.empty:
    st.warning(
        f"Highest drop-off page: {dropoff.idxmax()} "
        f"({dropoff.max()} sessions)"
    )

# Engagement Analysis
st.divider()

st.header("🔥 User Engagement Analysis")

# Calculate session-level metrics
engagement = filtered_df.groupby("session_id").agg(
    Pages_Visited=("page", "count"),
    Total_Duration=("duration", "sum")
).reset_index()

# Average engagement metrics
avg_pages = engagement["Pages_Visited"].mean()
avg_session_duration = engagement["Total_Duration"].mean()

# Classify engagement
engagement["Engagement_Level"] = engagement.apply(
    lambda row: "High Engagement"
    if row["Pages_Visited"] >= 3 and row["Total_Duration"] >= 60
    else "Low Engagement",
    axis=1
)

# Display metrics
col1, col2 = st.columns(2)

col1.metric("Average Pages per Session", f"{avg_pages:.2f}")
col2.metric("Average Session Duration", f"{avg_session_duration:.2f}")

# Engagement distribution
st.subheader("Engagement Distribution")

engagement_counts = engagement["Engagement_Level"].value_counts()

st.bar_chart(engagement_counts)

# Session details
st.subheader("Session Engagement Details")

st.dataframe(engagement, use_container_width=True)

# Findings and Business Recommendations
st.divider()

st.header("📌 Key Findings and Recommendations")

# Key findings
st.subheader("Key Findings")

if not filtered_df.empty:

    most_visited = filtered_df["page"].value_counts().idxmax()

    st.write(
        f"1. **Most Visited Page:** {most_visited}"
    )

    st.write(
        f"2. **Total Page Views:** {total_views}"
    )

    st.write(
        f"3. **Total Sessions:** {total_sessions}"
    )

    st.write(
        f"4. **Bounce Rate:** {bounce_rate:.2f}%"
    )

    st.write(
        f"5. **Average Session Duration:** "
        f"{avg_session_duration:.2f} seconds"
    )

    # Recommendations
    st.subheader("Business Recommendations")

    st.markdown("""
    - Improve pages with high visitor drop-offs.
    - Make website navigation simple and user-friendly.
    - Optimize website performance for mobile devices.
    - Improve content on highly visited pages.
    - Add clear call-to-action buttons.
    - Monitor user engagement regularly.
    """)

else:
    st.info("No data available for the selected devices.")

st.success("Web Traffic Analytics Report Completed!")
