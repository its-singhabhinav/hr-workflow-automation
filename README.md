# HR Workflow Automation Tool

**Tech:** Python · Google Apps Script · Google Sheets

Automated onboarding, payroll reporting, and employee tracking, reducing manual effort by ~30%.  
Integrated Sheets with Python to build scalable, low-maintenance RPA solutions for HR workflows.

---

## Features
- **Onboarding**: Auto-add employees from Google Form → Sheets → welcome email.
- **Payroll**: Aggregate timesheet + leave data → monthly payroll reports (CSV/PDF).
- **Employee Tracking**: Attrition & headcount dashboards, daily attendance tracking.
- **Integration**: Python scripts sync with Google Sheets API; Apps Script automates Sheets & email triggers.

## Structure
```
hr-workflow-automation/
├─ python/         # Python scripts for reporting & sync
├─ apps_script/    # Google Apps Script snippets
├─ data/samples/   # Sample HR datasets (CSV)
├─ docs/           # Setup & architecture guides
├─ requirements.txt
├─ README.md
└─ LICENSE
```

## Quickstart
1. `pip install -r requirements.txt`
2. Place your Google API `credentials.json` in repo root.
3. Run onboarding or payroll report:
```bash
python python/onboarding.py --sync
python python/payroll_report.py --month 2025-09
```
4. Deploy Apps Script snippets in your Google Workspace project.

## License
MIT
