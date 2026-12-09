import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Hospital Readmission Dashboard",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("diabetic_data.csv")

df = load_data()

# Create readmission flag
df["readmitted_30d"] = (
    df["readmitted"] == "<30"
).astype(int)

st.title("🏥 Hospital Readmission & Clinical Outcomes Dashboard")

# Sidebar Filters
st.sidebar.header("Filters")

selected_age = st.sidebar.multiselect(
    "Age Group",
    sorted(df["age"].dropna().unique()),
    default=sorted(df["age"].dropna().unique())
)

filtered_df = df[
    df["age"].isin(selected_age)
]

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Encounters",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Unique Patients",
    f"{filtered_df['patient_nbr'].nunique():,}"
)

col3.metric(
    "30-Day Readmission Rate",
    f"{filtered_df['readmitted_30d'].mean()*100:.1f}%"
)

col4.metric(
    "Average LOS",
    f"{filtered_df['time_in_hospital'].mean():.1f}"
)

st.divider()

# Readmission Distribution

readmit_counts = (
    filtered_df["readmitted"]
    .value_counts()
    .reset_index()
)

readmit_counts.columns = [
    "Readmission",
    "Count"
]

fig1 = px.pie(
    readmit_counts,
    names="Readmission",
    values="Count",
    title="Readmission Distribution"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Age Analysis

age_summary = (
    filtered_df
    .groupby("age")
    ["readmitted_30d"]
    .mean()
    .reset_index()
)

age_summary["Readmission Rate"] = (
    age_summary["readmitted_30d"] * 100
)

fig2 = px.bar(
    age_summary,
    x="age",
    y="Readmission Rate",
    title="30-Day Readmission Rate by Age Group"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# A1C Analysis

a1c_summary = (
    filtered_df
    .groupby("A1Cresult")
    ["readmitted_30d"]
    .mean()
    .reset_index()
)

a1c_summary["Readmission Rate"] = (
    a1c_summary["readmitted_30d"] * 100
)

fig3 = px.bar(
    a1c_summary,
    x="A1Cresult",
    y="Readmission Rate",
    title="Readmission Rate by HbA1c Result"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Previous Inpatient Utilization

ip_summary = (
    filtered_df
    .groupby("number_inpatient")
    ["readmitted_30d"]
    .mean()
    .reset_index()
)

ip_summary["Readmission Rate"] = (
    ip_summary["readmitted_30d"] * 100
)

fig4 = px.line(
    ip_summary,
    x="number_inpatient",
    y="Readmission Rate",
    title="Previous Inpatient Visits vs Readmission Rate"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.info(
"""
This dashboard explores associations between
hospital encounter characteristics and
30-day readmissions.

Observations represent correlation and
do not establish causation.
"""
)
