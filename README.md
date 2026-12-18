# Incident Documentation Toolkit

Templates and a small Python tool based on what I learned documenting and tracking 50+ security incidents during a cybersecurity internship at Milaha in Qatar. All sample data here is fictional and sanitised — no employer information is included.

## Contents
- `incident-template.md` — the fields every incident record should capture.
- `sample-incidents.csv` — fictional sample incident log.
- `log_summary.py` — Python script summarising incidents by severity and status.

## Run it
```bash
python3 log_summary.py sample-incidents.csv
```

## Why documentation is a security skill
Good records turn individual incidents into trends: repeat causes get fixed, response times improve, and management can see risk in numbers instead of anecdotes. Poor records mean every incident starts from zero.
