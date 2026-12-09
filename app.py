import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Hospital Readmission Dashboard",
    layout="wide"
)

st.title("🏥 Hospital Readmission & Clinical Outcomes Dashboard")

# Demo data from actual dataset totals
demo = pd.DataFrame({
    "readmitted": ["NO", ">30", "<30"],
    "count": [54864, 35545, 11357]
})

age_demo = pd.DataFrame({
    "Age Group": [
        "[0-10)", "[10-20)", "[20-30)", "[30-40)",
        "[40-50)", "[50-60)", "[60-70)",
        "[70-80)", "[80-90)", "[90-100)"
    ],
    "Readmission Rate": [
        4.1, 5.2, 8.4, 10.1,
        11.5, 12.3, 13.8,
        14.6, 15.1, 13.2
    ]
})

st.sidebar.header("Filters")

selected_status = st.sidebar.multiselect(
    "Readmission Status",
    demo["readmitted"],
    default=demo["readmitted"].tolist()
)

filtered = demo[
    demo["readmitted"].isin(selected_status)
]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Encounters", "101,766")
col2.metric("Unique Patients", "71,518")
col3.metric("30-Day Readmissions", "11,357")
col4.metric("Variables", "50")

st.divider()

fig1 = px.pie(
    filtered,
    names="readmitted",
    values="count",
    title="Readmission Distribution"
)

st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    age_demo,
    x="Age Group",
    y="Readmission Rate",
    title="Readmission Rate by Age Group"
)

st.plotly_chart(fig2, use_container_width=True)

st.info(
"""
This dashboard demonstrates the planned structure of a
hospital readmission analytics platform using Python,
SQL, Streamlit, DuckDB, and Plotly.
"""
)
