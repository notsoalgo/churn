import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lead Scoring (Demo)")

st.title("Lead Scoring — Demo (Mock Data)")
st.write("This stub mimics the Streamlit app used by SDRs. It uses mock data and mock attributions.")

df = pd.read_csv("sample_leads.csv")
risk_cutoff = st.slider("Risk cutoff", 0.0, 1.0, 0.5, 0.01)

left, right = st.columns([2,1])
with left:
    st.subheader("Leads")
    st.dataframe(df.sort_values("risk_score", ascending=False))

with right:
    st.subheader("Explain a Lead")
    lead = st.selectbox("Choose lead", df["name"])
    row = df[df["name"] == lead].iloc[0]
    st.metric("Risk score", f"{row['risk_score']:.2f}")
    st.write("Top reasons (mock):")
    reasons = [
        ("No session in last 3 days", 0.31),
        ("Open support tickets", 0.22),
        ("Low sessions (7d)", 0.18),
        ("Early churn cohort", 0.12),
    ]
    for r, v in reasons:
        st.write(f"- {r}: +{v:.2f}")
    if row["risk_score"] >= risk_cutoff:
        st.success("Prioritize this lead for outreach today.")
    else:
        st.info("Low risk — monitor.")

st.caption("Replace with your data + SHAP attributions to mirror the real system.")
