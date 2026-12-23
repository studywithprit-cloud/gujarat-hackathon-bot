# Hackathon Application Tools

A collection of scripts for discovering events and preparing applications on different registration platforms.

**Python · Browser automation**

## How it works

`apply_all.py` coordinates platform-specific scripts. Review `apply_devfolio.py` and `apply_google_forms.py` individually before using any browser automation.

## Inspect the project

For a local syntax check, run the following from the repository root. It does not sign in or submit applications.

```powershell
python -m py_compile apply_all.py apply_devfolio.py apply_google_forms.py scraper.py
```

## What to check

Inspect the expected configuration fields and form mappings against a test form. Confirm that the destination and answers are correct before any submission.

## Scope and limitations

The personal configuration and résumé are intentionally excluded. Executing submission scripts may send personal data to external forms. Keep them disabled unless you intend that action.
