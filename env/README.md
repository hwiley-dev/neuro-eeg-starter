# Environment Notes

Use this folder to track anything related to reproducible environments (venv details, Conda exports, pip requirements).

## Quick Commands

1. Activate env: `source .venv/bin/activate`
2. Freeze packages: `pip freeze > requirements.txt`
3. Rebuild elsewhere: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`

Record deviations (e.g., "installed custom fork of MNE") inside dated markdown files here.
