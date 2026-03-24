# ============================================================
#  CONCENTRIX — Customer Service Automation Script
#  Beginner-friendly | Windows | Form Filling + Screenshots
# ============================================================
#
#  WHAT THIS SCRIPT DOES:
#  1. Opens a practice form in your browser
#  2. Reads customer records from customers.csv
#  3. Automatically fills in each record (name, email, etc.)
#  4. Takes a screenshot after each submission
#  5. Saves a tidy HTML report in the /screenshots folder
#
#  HOW TO RUN:
#  1. Double-click "1_install.bat" first (only once)
#  2. Open practice_form.html in Chrome
#  3. Click on the "Ticket ID" field on the form
#  4. Double-click "2_run.bat"  ← that's it!
# ============================================================

import pyautogui       # Controls mouse and keyboard
import time            # For pauses between actions
import csv             # To read the customers.csv file
import os              # For folder/file operations
import datetime        # For timestamps on screenshots


# ── SAFETY SETTING ──────────────────────────────────────────
# If anything goes wrong, move your mouse to the TOP-LEFT
# corner of the screen — the script will immediately stop.
pyautogui.FAILSAFE = True

# This adds a small pause between every mouse/keyboard action.
# 0.4 seconds is safe. You can lower to 0.2 when confident.
pyautogui.PAUSE = 0.4


# ── SETTINGS (change these if needed) ───────────────────────
TYPING_SPEED   = 0.05   # Seconds between each keystroke (lower = faster)
WAIT_AFTER_SUBMIT = 2   # Seconds to wait after submitting each form
SCREENSHOT_DIR = "screenshots"  # Folder where screenshots are saved

# These are the columns in your CSV, in the same order as
# the form fields (left-to-right, top-to-bottom tab order)
FIELD_ORDER = [
    "ticket_id",
    "name",
    "email",
    "phone",
    "issue_type",
    "priority",
    "notes"
]


# ── HELPER FUNCTIONS ────────────────────────────────────────

def setup_screenshot_folder():
    """Create the screenshots folder if it doesn't exist."""
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"  Created folder: {SCREENSHOT_DIR}/")


def take_screenshot(label):
    """
    Take a screenshot and save it with a timestamp.
    Example filename: screenshots/20260323_143055_TKT001.png
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = os.path.join(SCREENSHOT_DIR, f"{timestamp}_{label}.png")
    pyautogui.screenshot(filename)
    print(f"  📸 Screenshot saved: {filename}")
    return filename


def clear_and_type(text):
    """
    Clear the current field and type the new value.
    Uses Ctrl+A to select all existing text first.
    """
    pyautogui.hotkey("ctrl", "a")   # Select all text in field
    pyautogui.press("delete")        # Delete it
    pyautogui.typewrite(str(text), interval=TYPING_SPEED)


def fill_one_record(record):
    """
    Fill a single customer record into the form.
    Assumes your cursor is already in the FIRST field of the form.

    Args:
        record: a dictionary like {"ticket_id": "TKT-001", "name": "Sarah", ...}
    """
    print(f"\n  Filling: {record.get('ticket_id','?')} — {record.get('name','?')}")

    for field_name in FIELD_ORDER:
        value = record.get(field_name, "")   # Get value, default to blank
        clear_and_type(value)
        pyautogui.press("tab")               # Move to the next field
        time.sleep(0.1)                      # Tiny pause for stability

    print(f"  ✓ All fields filled for {record.get('name','?')}")


def submit_form():
    """Press Enter to submit the form."""
    pyautogui.press("enter")
    print("  → Form submitted")
    time.sleep(WAIT_AFTER_SUBMIT)


def generate_html_report(screenshot_files, total_time):
    """
    Create a simple HTML report showing all screenshots.
    Saved as: screenshots/REPORT_YYYYMMDD.html
    Open it in any browser to review the session.
    """
    timestamp  = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(SCREENSHOT_DIR, f"REPORT_{timestamp}.html")

    # Build the image rows
    image_rows = ""
    for i, filepath in enumerate(screenshot_files, 1):
        filename = os.path.basename(filepath)
        image_rows += f"""
        <div class="card">
            <div class="card-num">#{i}</div>
            <div class="card-name">{filename}</div>
            <img src="{filename}" alt="{filename}" />
        </div>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Concentrix Automation Report</title>
    <style>
        body      {{ font-family: Segoe UI, sans-serif; background: #f0f4f8; margin: 0; padding: 30px; }}
        h1        {{ color: #003087; font-size: 26px; margin-bottom: 4px; }}
        .subtitle {{ color: #555; margin-bottom: 30px; font-size: 14px; }}
        .stats    {{ display: flex; gap: 20px; margin-bottom: 30px; }}
        .stat     {{ background: white; border-radius: 10px; padding: 16px 24px;
                     box-shadow: 0 2px 8px rgba(0,0,0,0.08); min-width: 120px; }}
        .stat-num {{ font-size: 32px; font-weight: bold; color: #003087; }}
        .stat-lbl {{ font-size: 12px; color: #888; text-transform: uppercase; }}
        .grid     {{ display: flex; flex-wrap: wrap; gap: 20px; }}
        .card     {{ background: white; border-radius: 10px; padding: 14px;
                     box-shadow: 0 2px 8px rgba(0,0,0,0.08); width: 280px; }}
        .card-num {{ font-size: 11px; color: #aaa; }}
        .card-name{{ font-size: 13px; font-weight: 600; color: #333; margin-bottom: 8px;
                     word-break: break-all; }}
        .card img {{ width: 100%; border-radius: 6px; border: 1px solid #eee; }}
        .badge    {{ display: inline-block; background: #e6f0ff; color: #003087;
                     border-radius: 20px; padding: 4px 12px; font-size: 12px;
                     font-weight: 600; margin-bottom: 20px; }}
    </style>
</head>
<body>
    <h1>🤖 Concentrix Automation Report</h1>
    <div class="subtitle">Generated: {datetime.datetime.now().strftime('%B %d, %Y at %H:%M:%S')}</div>
    <span class="badge">✅ Session Complete</span>
    <div class="stats">
        <div class="stat">
            <div class="stat-num">{len(screenshot_files)}</div>
            <div class="stat-lbl">Screenshots</div>
        </div>
        <div class="stat">
            <div class="stat-num">{round(total_time, 1)}s</div>
            <div class="stat-lbl">Total Time</div>
        </div>
        <div class="stat">
            <div class="stat-num">{len(screenshot_files)}</div>
            <div class="stat-lbl">Records Done</div>
        </div>
    </div>
    <div class="grid">
        {image_rows}
    </div>
</body>
</html>"""

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\n  📊 HTML Report saved: {report_path}")
    return report_path


# ── MAIN SCRIPT ─────────────────────────────────────────────

def main():
    print("=" * 55)
    print("  CONCENTRIX — PyAutoGUI Automation Starting...")
    print("=" * 55)
    print()
    print("  ⚠  IMPORTANT: Click on the FIRST field of your")
    print("     form NOW. You have 5 seconds before typing starts.")
    print()

    # 5-second countdown so you can click the first form field
    for i in range(5, 0, -1):
        print(f"     Starting in {i}...", end="\r")
        time.sleep(1)

    print("  🚀 Starting automation!                        ")
    print()

    # Setup
    setup_screenshot_folder()
    screenshot_files = []
    start_time = time.time()

    # Read all records from the CSV file
    csv_file = "data/customers.csv"
    if not os.path.exists(csv_file):
        print(f"  ❌ ERROR: Cannot find {csv_file}")
        print("     Make sure customers.csv is in the data/ folder.")
        input("\n  Press Enter to exit...")
        return

    with open(csv_file, newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))

    print(f"  Found {len(records)} customer records to process.\n")

    # Process each record
    for i, record in enumerate(records, 1):
        print(f"  [{i}/{len(records)}] Processing record...")

        try:
            # Fill the form fields
            fill_one_record(record)

            # Take a screenshot BEFORE submitting (proof of fill)
            label = record.get("ticket_id", f"record_{i}").replace("-", "")
            screenshot_path = take_screenshot(label)
            screenshot_files.append(screenshot_path)

            # Submit the form
            submit_form()

        except pyautogui.FailSafeException:
            print("\n  🛑 STOPPED: Mouse moved to top-left corner (FailSafe).")
            print("     Run the script again to restart.")
            break
        except Exception as e:
            print(f"  ⚠  Skipped record {i} due to error: {e}")
            continue

    # Final summary
    total_time = time.time() - start_time
    records_done = len(screenshot_files)

    print()
    print("=" * 55)
    print("  ✅ AUTOMATION COMPLETE")
    print("=" * 55)
    print(f"  Records processed : {records_done} / {len(records)}")
    print(f"  Total time        : {round(total_time, 1)} seconds")
    if records_done > 0:
        avg = round(total_time / records_done, 1)
        print(f"  Average per record: {avg} seconds")
        saved = round((90 - avg) * records_done / 60, 1)
        print(f"  ⏱  Estimated time saved vs manual: ~{saved} minutes")
    print()

    # Generate the HTML report
    if screenshot_files:
        report_path = generate_html_report(screenshot_files, total_time)
        print(f"\n  Open this file in Chrome to see your audit report:")
        print(f"  👉  {os.path.abspath(report_path)}")

    print()
    input("  Press Enter to exit...")


# This line makes the script run when you double-click it
if __name__ == "__main__":
    main()
