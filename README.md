# Concentrix Automation — Quick Start Guide (Windows)

## Your Files at a Glance

```
📁 concentrix_automation/
 ├── 1_install.bat        ← Run this FIRST (installs Python packages)
 ├── 2_run.bat            ← Run this to START the automation
 ├── automate.py          ← The main script (you don't need to edit this)
 ├── practice_form.html   ← The practice form — open in Chrome to test
 ├── data/
 │   └── customers.csv    ← Your customer records (edit these!)
 └── screenshots/         ← Auto-created: screenshots + HTML report saved here
```

---

## Run It in 4 Steps

### ✅ Step 1 — Install Python
If you haven't already: https://python.org/downloads
- Download Python 3.11 or newer
- During install, check **"Add Python to PATH"** ← very important!

### ✅ Step 2 — Install packages (once only)
Double-click **`1_install.bat`**
Wait for it to finish, then close it.

### ✅ Step 3 — Open the practice form
Double-click **`practice_form.html`** → opens in Chrome.
This is your fake CRM form. The automation will type into it.

### ✅ Step 4 — Run the automation
1. Click on the **"Ticket ID"** field on the form (first field)
2. Double-click **`2_run.bat`**
3. Watch it fill in all 5 customer records automatically!

---

## After It Runs

Open the `screenshots/` folder.
You'll find:
- One `.png` screenshot per record (proof it was filled)
- One `REPORT_....html` file → open in Chrome to see the full audit report

---

## Customise Your Customer Records

Open `data/customers.csv` in Excel or Notepad.
The columns must stay in this exact order:
```
ticket_id, name, email, phone, issue_type, priority, notes, status
```
Add as many rows as you need. The script processes all of them.

---

## Emergency Stop

If anything goes wrong — move your mouse to the **top-left corner** of the screen. The script stops instantly.

---

## Common Problems

| Problem | Fix |
|---|---|
| `python is not recognized` | Reinstall Python and check "Add to PATH" |
| Script types in wrong window | Click the Ticket ID field BEFORE running 2_run.bat |
| Form doesn't show log table | Make sure you're using Chrome or Edge |
| Screenshot folder is empty | Check the `logs/` folder for error messages |

---

## For Your Scrum Presentation

**Demo script (60 seconds):**
1. Show the CSV with 5 customer records — "this is what we'd type manually"
2. Open the practice form — "this is our CRM"  
3. Run `2_run.bat` — let it fill all 5 records live
4. Open the HTML report — "automatic audit trail, zero errors"

That's your before/after in under 60 seconds.
