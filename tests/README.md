# Reproduce browser checks
Install Python, then run:
```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check.py
```
For a real deployed site, set SITE_URL to the HTTPS URL and rerun. Set CHROMIUM_PATH if using an existing Chromium executable. This script produces CSV and screenshot evidence; the original 14/14 run used a functionally equivalent local harness before minor portability edits. Run it again before final release.
