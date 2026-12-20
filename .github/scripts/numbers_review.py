import datetime, subprocess, yaml

today = datetime.date.today()
month = today.month
calendar = {
    1: ["Standard mileage rates and new-year forms are out: update any mileage figures.",
        "Confirm the IRS filing season start date and refresh the Tax Season pages.",
        "Saver's Match: check Form 8880-A and the income limits table."],
    2: ["IRS quarterly interest rates for Q2 are usually announced in late Feb or March."],
    3: ["Review estimated tax due dates and the April filing deadline notes."],
    4: ["Post-filing-season review: refresh the Tax Season page with deadlines and extensions."],
    5: ["HSA limits for next year are usually announced around May."],
    6: ["Mid-year check of the OBBBA pages against new IRS guidance."],
    7: ["Review Washington and California state-tax pages against the latest agency guidance."],
    8: ["IRS quarterly interest rates for Q4 are usually announced in late Aug."],
    9: ["Check for new IRS guidance and proposed regulations affecting OBBBA provisions."],
    10: ["Social Security wage base for next year is usually announced in October.",
         "Watch for the 401(k)/IRA limits notice."],
    11: ["IRS inflation adjustments for next year (Rev. Proc.): update every 'tax year' figure.",
         "401(k), IRA and HSA limits for next year.",
         "Quarterly interest rates for Q1 of next year."],
    12: ["Standard mileage rates for next year.",
         "Review the Tax Season checklist for the coming filing season."],
}
with open("_data/numbers.yml", encoding="utf-8") as f:
    rows = yaml.safe_load(f)

stale = []
for r in rows:
    checked = datetime.date.fromisoformat(str(r["last_checked"]))
    age = (today - checked).days
    if r.get("status") != "verified" or age > 60:
        stale.append(f"- [ ] {r['en']} ({r['value']}): last checked {r['last_checked']}, status {r.get('status')}")

lines = [f"Monthly review for {today.strftime('%B %Y')}. Verify against the original source before changing any figure.", "",
         "## This month's usual updates"]
lines += [f"- [ ] {item}" for item in calendar.get(month, [])]
lines += ["", "## Figures that need checking (unverified or last checked over 60 days ago)"]
lines += stale or ["- None"]
lines += ["", "Update _data/numbers.yml (value, source, last_checked) and commit."]
with open("body.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
subprocess.run(["gh", "issue", "create", "--title", f"Numbers review - {today.isoformat()}",
                "--body-file", "body.md"], check=True)
