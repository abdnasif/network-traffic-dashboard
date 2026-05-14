import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Network Traffic Dashboard", layout="wide")

st.title("🌐 Network Traffic Analysis Dashboard")

st.markdown("""
### Key Insights
- High-volume connections are mostly linked to Exploits and DoS traffic.
- Exploits and DoS generate high packet activity.
- Connection duration alone is not enough to identify abnormal traffic.
- TCP dominates heavy traffic connections.
""")

df = pd.read_csv("data/UNSW_NB15_training-set.csv")

# Sidebar filters
st.sidebar.header("Filters")

attack_filter = st.sidebar.multiselect(
    "Select Attack Category",
    options=df["attack_cat"].unique(),
    default=df["attack_cat"].unique()
)

filtered_df = df[df["attack_cat"].isin(attack_filter)]

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Connections", len(filtered_df))
col2.metric("Attack Ratio %", round(filtered_df["label"].mean() * 100, 2))
col3.metric("Top Protocol", filtered_df["proto"].mode()[0])
col4.metric("Max Source Bytes", int(filtered_df["sbytes"].max()))

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Attack Categories Distribution")
    fig, ax = plt.subplots()
    filtered_df["attack_cat"].value_counts().plot(kind="bar", ax=ax)
    ax.set_xlabel("Attack Category")
    ax.set_ylabel("Count")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

with col2:
    st.subheader("Top Protocols")
    fig, ax = plt.subplots()
    filtered_df["proto"].value_counts().head(10).plot(kind="bar", ax=ax)
    ax.set_xlabel("Protocol")
    ax.set_ylabel("Count")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

col3, col4 = st.columns(2)

with col3:
    st.subheader("Average Duration by Attack Type")
    fig, ax = plt.subplots()
    filtered_df.groupby("attack_cat")["dur"].mean().sort_values().plot(kind="barh", ax=ax)
    ax.set_xlabel("Average Duration")
    st.pyplot(fig)

with col4:
    st.subheader("Average Packets by Attack Type")
    fig, ax = plt.subplots()
    filtered_df.groupby("attack_cat")["spkts"].mean().sort_values().plot(kind="barh", ax=ax)
    ax.set_xlabel("Average Source Packets")
    st.pyplot(fig)

st.divider()

st.subheader("Top 10 Heavy Traffic Connections")
heavy = filtered_df.nlargest(10, "sbytes")[["proto", "service", "sbytes", "dur", "attack_cat"]]
st.dataframe(heavy, use_container_width=True)
st.info(
    "Most heavy traffic connections are TCP-based and associated with Exploits or DoS, "
    "which indicates abnormal high-volume network behavior."
)

st.subheader("Raw Data Sample")
st.dataframe(filtered_df.head(100), use_container_width=True)