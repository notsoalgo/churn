# Churn Prediction + Lead Scoring (Docs Pack)

This folder contains:
- `CASE_STUDY.md` — one‑pager with problem → solution → impact
- `LINKS.md` — space to paste demo links
- `requirements.txt` — libs used in the prototype
- `app_stub.py` — minimal Streamlit demo with mock data
- `sample_leads.csv` — toy dataset to render the UI

## Quick demo (local)
```bash
pip install -r requirements.txt
streamlit run app_stub.py
```
The app loads `sample_leads.csv` and shows a **lead list** with a **Why?** panel (mock SHAP features). Replace with your data to customize.

## Notes
- The real system used PostgreSQL + nightly retraining via cron on EC2.
- Explanations used SHAP values; in the stub we show mock attributions.
