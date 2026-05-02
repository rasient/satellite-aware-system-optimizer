# Satellite-Aware System Optimizer

A small Streamlit prototype that connects Earth Index-style geospatial pattern discovery with a systems-thinking decision layer.

## What it does

This app helps you structure analysis around satellite-detected patterns, such as:

- water retention and drought risk
- precision irrigation
- energy infrastructure planning
- transport and logistics corridors

It does **not** directly call Earth Index yet. Instead, it is designed as the system layer that can sit after Earth Index or another satellite analysis tool.

## Suggested workflow

1. Use Earth Index or satellite imagery to identify a pattern.
2. Upload a screenshot or reference image into this app.
3. Choose the relevant use case.
4. Score the pattern by confidence, impact, feasibility, complexity, and speed.
5. Export a system diagnosis.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment

You can deploy it on Streamlit Community Cloud:

1. Create a GitHub repo.
2. Upload `app.py`, `requirements.txt`, and this `README.md`.
3. Go to Streamlit Community Cloud.
4. Connect the repo.
5. Set main file path to `app.py`.

## Future improvements

- Earth Index API connector if available
- Map view with candidate locations
- CSV import/export for detected sites
- Intervention cost model
- Risk heatmap
- Comparison dashboard across regions
