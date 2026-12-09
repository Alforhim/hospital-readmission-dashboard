import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Hospital Readmission Dashboard",
    layout="wide"
)

st.title("🏥 Hospital Readmission & Clinical Outcomes Dashboard")

st.markdown("""
Interactive healthcare analytics dashboard built using:

- Python
- SQL
- Streamlit
- Plotly
- DuckDB
""")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Encounters", "101,766")
col2.metric("Unique Patients", "71,518")
col3.metric("30-Day Readmissions", "11,357")
col4.metric("Variables", "50")

st.divider()

demo = pd.DataFrame({
    "Readmission Status": ["No", ">30 Days", "<30 Days"],
    "Count": [54864, 35545, 11357]
})

fig = px.pie(
    demo,
    names="Readmission Status",
    values="Count",
    title="Readmission Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.info(
"""
Portfolio project demonstrating hospital readmission analytics
using the Diabetes 130-US Hospitals dataset.
"""
)
