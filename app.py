import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# Page Config
st.set_page_config(page_title="YouTube Dashboard", layout="wide")


# Load Data
data = pd.read_csv("data/youtube_data.csv")

# Clean column names
data.columns = data.columns.str.strip().str.lower()


# Title
st.title("📊 YouTube Channel Analytics Dashboard")
st.markdown("Analyze top YouTube channels using interactive visualizations")

# Sidebar Filters
st.sidebar.header("🔍 Filters")

selected_channel = st.sidebar.selectbox("Select Channel", data["title"])

selected_country = st.sidebar.selectbox("Select Country", data["country"].unique())

country_filtered = data[data["country"] == selected_country]

st.subheader("📌 Channels from Selected Country")
st.write(country_filtered)

# Metrics (Top Section)
col1, col2, col3 = st.columns(3)

top_channel = data.loc[data["subscribers"].idxmax()]["title"]
avg_subs = int(data["subscribers"].mean())
total_channels = data.shape[0]

col1.metric("🏆 Top Channel", top_channel)
col2.metric("📊 Avg Subscribers", avg_subs)
col3.metric("📺 Total Channels", total_channels)

# Filtered Data
filtered = data[data["title"] == selected_channel]

st.subheader("📌 Selected Channel Details")
st.write(filtered)

# Charts Section
col1, col2 = st.columns(2)

# 8. GRAPHS (MAIN PART)
col1, col2 = st.columns(2)

# 📊 Histogram
with col1:
    st.subheader("📈 Subscriber Distribution")

    fig, ax = plt.subplots()
    ax.hist(data["subscribers"], bins=20)
    ax.set_title("Distribution of Subscribers")
    ax.set_xlabel("Subscribers")
    ax.set_ylabel("Number of Channels")

    st.pyplot(fig)

    st.markdown("💡 Most channels have lower subscribers, few have very high.")

# 📊 Top 10
with col2:
    st.subheader("🏆 Top 10 Channels")

    top10 = data.sort_values(by="subscribers", ascending=False).head(10)

    fig, ax = plt.subplots()
    ax.barh(top10["title"], top10["subscribers"])
    ax.set_title("Top 10 Channels by Subscribers")
    ax.set_xlabel("Subscribers")
    ax.set_ylabel("Channel")

    ax.invert_yaxis()

    st.pyplot(fig)

    st.markdown("💡 Top channels dominate the platform.")

st.markdown("---")

# 9. COUNTRY ANALYSIS
st.subheader("🌍 Country-wise Analysis")

col1, col2 = st.columns(2)

# Country count
with col1:
    country_counts = data["country"].value_counts().head(10)

    fig, ax = plt.subplots()
    ax.barh(country_counts.index, country_counts.values)
    ax.set_title("Top Countries by Channels")
    ax.set_xlabel("Number of Channels")

    ax.invert_yaxis()

    st.pyplot(fig)

# Country subscribers
with col2:
    country_subs = data.groupby("country")["subscribers"].sum().sort_values(ascending=False).head(10)

    fig, ax = plt.subplots()
    ax.barh(country_subs.index, country_subs.values)
    ax.set_title("Top Countries by Subscribers")
    ax.set_xlabel("Subscribers")

    ax.invert_yaxis()

    st.pyplot(fig)

st.markdown("---")



# Data Table
st.subheader("📄 Full Dataset")
st.dataframe(data)
