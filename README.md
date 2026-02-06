# Truemarkets Risk Scoring and Semantic Audit System

A Streamlit application for detecting non-binding semantics in event descriptions and evaluating their potential settlement-dispute risk.

## Features
- Risk score (0-100)
- Risk level (Low/Medium/High/Critical)
- Impacted fund-safety dimensions
- Strong-binding rewrite suggestions
- Strong-binding event template generation

## Quick Start
```bash
./start.sh
```

Or run manually:
```bash
python -m venv .venv
source .venv/bin/activate
PIP_USER=0 python3 -m pip install --no-user -r requirements.txt
streamlit run app.py
```

## Project Structure
- `app.py`: Streamlit interface and result presentation
- `src/semantic_audit.py`: Core logic for `get_semantic_audit`
