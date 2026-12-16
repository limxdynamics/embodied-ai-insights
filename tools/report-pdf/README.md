# Report PDF

Builds the print-ready PDFs that are attached to each monthly release.

```bash
pip install markdown beautifulsoup4
npm install playwright && npx playwright install chromium
python3 tools/report-pdf/build.py monthly-report/2026-11
```

This writes `embodied-ai-insights-<month>.pdf` and `embodied-ai-insights-<month>-en.pdf` into the report folder. Attach both to the GitHub Release tagged `<month>` (for example `2026-11`): the README badges link to the release assets, so downloads are counted.

Fonts: Noto Sans CJK for Chinese, Liberation Sans for English.
