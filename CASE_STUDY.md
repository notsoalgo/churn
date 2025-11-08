# Churn Prediction + Lead Scoring — Scrappy High-Impact Case Study

## Context
SMB SaaS with rising trial churn and no central data team. Data scattered across CSV exports (CRM), Google Sheets, and WhatsApp chats.

## What I shipped (in one week)
- **ETL**: Python scripts to clean/merge CRM & chat exports into **PostgreSQL**.
- **Model**: **XGBoost** classifier (class-weighted), calibrated probabilities; **SHAP** for feature attribution.
- **App**: Lightweight **Streamlit** UI for SDRs (lead list + “Why this score?” panel).
- **Ops**: Single **EC2** box, `cron` for nightly retraining and hourly scoring; Slack/Email alerts on failures.

## Impact
- **~15% reduction in churn** in the next cohort.
- **91% F1** on the held‑out set; AUC 0.93.
- **~20% lift in outreach ROI** by prioritizing the top decile leads with clear reasons.
- Adopted by **6 SDRs** within the first week; used in daily standup.

## Why it worked
- Built trust by exposing **explanations** (SHAP values) for every scored lead.
- Optimized for **speed-to-value**: single-instance deploy, no heavy MLOps.
- Closed the loop with weekly feedback from SDRs → feature tweaks and thresholds.

## Screens (what the UI shows)
- Lead table: name, last_seen, plan_stage, risk_score, **Top reasons** (e.g., “no session last 3 days”, “support ticket unresolved”).
- Drilldown: SHAP waterfall for a single lead.

## Tech
Python, Pandas, scikit-learn, XGBoost, SHAP, Streamlit, PostgreSQL, AWS EC2, cron.

