# Follow-up finder. Reads a contact file and reports. It never sends anything.
# Holiday check. Asks a free public API for public holidays. Sends no personal data.
import csv
import json
import urllib.error
import urllib.request
from datetime import date, timedelta

# Settings. Change these here, not in the code below.
FILE = "sample_contacts.csv"  # the contact file to read
FOLLOW_UP_DAYS = 7  # days after the last touch before a contact is due
TODAY = date(2026, 11, 18)  # use date.today() for a real run


def get_holidays(year, country="US"):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/{country}"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            print("Status:", response.status)
            data = json.load(response)
    except urllib.error.HTTPError as error:
        print("The holiday service answered with status", error.code, "so the holiday check is skipped.")
        return {}
    except (urllib.error.URLError, TimeoutError):
        print("Could not reach the holiday service, so the holiday check is skipped.")
        return {}
    except ValueError:
        print("The answer was not the JSON we expected, so the holiday check is skipped.")
        return {}
    holidays = {}
    for item in data:
        if item["global"]:
            holidays[item["date"]] = item["name"]
    return holidays


def touch_by(last_touch, holidays):
    # FOLLOW_UP_DAYS after the last touch. On a weekend or holiday, move to the day before.
    day = last_touch + timedelta(days=FOLLOW_UP_DAYS)
    while day.weekday() >= 5 or day.isoformat() in holidays:
        day = day - timedelta(days=1)
    return day

counts = {}
seen = set()
rows_seen = set()
duplicates = []
skipped = 0
due = []
not_due = []
with open(FILE, newline="") as f:
    for row in csv.DictReader(f):
        # Clean each value: no extra spaces, stage in the same case.
        name = row["first_name"].strip()
        company = row["company"].strip()
        stage = row["stage"].strip().title()
        # Skip rows with no stage, and count them.
        if stage == "":
            skipped += 1
            continue
        # Same first name at the same company is a possible duplicate. Flag it.
        key = (name.lower(), company.lower())
        if key in seen:
            duplicates.append(name + ", " + company)
        seen.add(key)
        # Count a row that repeats every value only once. Any other match
        # stays in the counts, because it may be a different person.
        row_key = key + (stage, row["last_activity"].strip())
        if row_key in rows_seen:
            continue
        rows_seen.add(row_key)
        counts[stage] = counts.get(stage, 0) + 1
        # Due: in Outreach or Connected, FOLLOW_UP_DAYS or more since the last touch.
        if stage in ("Outreach", "Connected"):
            last_touch = date.fromisoformat(row["last_activity"].strip())
            days = (TODAY - last_touch).days
            if days >= FOLLOW_UP_DAYS:
                due.append((days, name, company, stage))
            else:
                not_due.append((last_touch, name, company, stage))
# One call per run, above the part that prints the results.
holidays = get_holidays(2026)
print("Not due yet, with a suggested touch-by date:")
for last_touch, name, company, stage in sorted(not_due):
    print(" ", name, "at", company, "|", stage, "| touch by", touch_by(last_touch, holidays).strftime("%a, %b %d"))
print("Contacts per stage:")
for stage, number in counts.items():
    print(" ", stage, number)
print("Skipped, no stage:", skipped)
print("Possible duplicates to check in GHL:", duplicates)
print("Due for a follow-up (" + str(FOLLOW_UP_DAYS) + " or more days since the last touch):")
if not due:
    print("  Nobody is due today")
for days, name, company, stage in sorted(due, reverse=True):
    print(" ", name, "at", company, "|", stage, "|", days, "days")
