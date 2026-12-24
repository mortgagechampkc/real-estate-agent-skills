#!/usr/bin/env python3
"""Date math and calendar files for a contract-to-close timeline.

Standard library only. Works on Python 3.8 or later.

This script does arithmetic. It does not know any contract, any state's rules,
or any holiday list. Every date, day count, counting rule and holiday comes
from the person using it. Confirm every result against the signed contract.

Commands
--------
  add       Count N days from a start date.
              deadlines.py add --start 2027-01-08 --days 10
              deadlines.py add --start 2027-01-08 --days 3 --mode business \
                  --holidays 2027-01-18 --show-steps
              deadlines.py add --start 2027-02-19 --days 1 --before
  weekday   Day of the week for a date.
              deadlines.py weekday --date 2027-02-19
  between   Number of days from one date to another.
              deadlines.py between --start 2027-01-08 --end 2027-02-19
  build     Turn a JSON spec into a sorted timeline (markdown or JSON) and,
            with --ics, a calendar file.
              deadlines.py build --spec timeline.json --ics timeline.ics
  selftest  Run the built-in checks.

Dates are YYYY-MM-DD. M/D/YYYY (U.S. order) is also accepted.

Counting rules
--------------
  mode                 "calendar" counts every day. "business" counts Monday
                       to Friday and skips any date listed in holidays.
  count_start_day      false (default): day 1 is the day after the start date.
                       true: the start date itself is day 1.
  if_non_business_day  "none" (default): leave the date where it lands.
                       "next": move a date that lands on a weekend or listed
                       holiday to the next business day.
                       "previous": move it back to the previous business day.
  holidays             Dates the contract treats as non-business days. The
                       script has no holiday list of its own.

Spec format for build
---------------------
{
  "title": "123 Main St",
  "today": "2027-01-11",
  "rules": {"mode": "calendar", "count_start_day": false,
            "if_non_business_day": "none", "holidays": [],
            "confirmed": true},
  "reminder_days_before": 2,
  "items": [
    {"id": "effective", "name": "Effective date", "date": "2027-01-08",
     "source": "contract, first page"},
    {"id": "insp", "name": "Inspection period ends", "days": 10,
     "from": "effective", "who": "Buyer"},
    {"id": "closing", "name": "Closing", "date": "2027-02-19"},
    {"id": "walk", "name": "Final walk-through", "days": 1,
     "from": "closing", "before": true},
    {"id": "title", "name": "Title objections due"}
  ]
}

An item has either "date" (given) or "days" plus "from" (calculated from
another item's id). An item with neither is listed as not provided. Any item
may override mode, count_start_day or if_non_business_day, and may carry
"who", "source", "notes", "time" and "reminder_days_before".
"""

import argparse
import datetime as dt
import hashlib
import json
import sys

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
            "Saturday", "Sunday"]
MODES = ("calendar", "business")
ROLLS = ("none", "next", "previous")
MAX_DAYS = 3660


class SpecError(ValueError):
    """A problem with the input that the user can fix."""


def parse_date(text):
    if isinstance(text, dt.date):
        return text
    s = str(text).strip()
    try:
        if "-" in s:
            y, m, d = s.split("-")
            return dt.date(int(y), int(m), int(d))
        if "/" in s:
            m, d, y = s.split("/")
            if len(y) != 4:
                raise ValueError("year needs four digits")
            return dt.date(int(y), int(m), int(d))
    except ValueError as exc:
        raise SpecError(f"Could not read the date '{s}': {exc}. "
                        "Use YYYY-MM-DD.") from None
    raise SpecError(f"Could not read the date '{s}'. Use YYYY-MM-DD.")


def parse_holidays(value):
    if not value:
        return frozenset()
    if isinstance(value, str):
        value = [v for v in value.split(",") if v.strip()]
    return frozenset(parse_date(v) for v in value)


def is_business_day(day, holidays):
    return day.weekday() < 5 and day not in holidays


def describe_non_business(day, holidays):
    if day in holidays:
        return "a listed holiday"
    if day.weekday() >= 5:
        return "a " + WEEKDAYS[day.weekday()]
    return ""


def roll(day, rule, holidays):
    """Move a date off a weekend or holiday if the rule says to."""
    if rule == "none" or is_business_day(day, holidays):
        return day
    step = dt.timedelta(days=1 if rule == "next" else -1)
    moved = day
    for _ in range(MAX_DAYS):
        moved += step
        if is_business_day(moved, holidays):
            return moved
    raise SpecError("Could not find a business day. Check the holiday list.")


def count_days(start, days, mode="calendar", count_start_day=False,
               before=False, if_non_business_day="none", holidays=frozenset()):
    """Return (result, landed, steps).

    landed is the date before any weekend or holiday move. steps is a list of
    (day_number, date) pairs showing the count.
    """
    if mode not in MODES:
        raise SpecError(f"mode must be one of {MODES}, not '{mode}'.")
    if if_non_business_day not in ROLLS:
        raise SpecError(f"if_non_business_day must be one of {ROLLS}, "
                        f"not '{if_non_business_day}'.")
    try:
        days = int(days)
    except (TypeError, ValueError):
        raise SpecError(f"days must be a whole number, not '{days}'.") from None
    if days < 0:
        days, before = -days, not before
    if days > MAX_DAYS:
        raise SpecError(f"days is limited to {MAX_DAYS}.")
    step = dt.timedelta(days=-1 if before else 1)
    steps = []
    current = start
    counted = 0
    if days == 0:
        landed = start
    elif mode == "calendar":
        if count_start_day:
            counted = 1
            steps.append((1, current))
        while counted < days:
            current += step
            counted += 1
            steps.append((counted, current))
        landed = current
    else:
        if count_start_day and is_business_day(current, holidays):
            counted = 1
            steps.append((1, current))
        guard = 0
        while counted < days:
            current += step
            guard += 1
            if guard > MAX_DAYS * 2:
                raise SpecError("Could not finish the count. "
                                "Check the holiday list.")
            if is_business_day(current, holidays):
                counted += 1
                steps.append((counted, current))
        landed = current
    result = roll(landed, if_non_business_day, holidays)
    return result, landed, steps


def days_between(start, end, mode="calendar", holidays=frozenset()):
    """Days from start to end, not counting the start date."""
    if mode not in MODES:
        raise SpecError(f"mode must be one of {MODES}, not '{mode}'.")
    if mode == "calendar":
        return (end - start).days
    sign = 1 if end >= start else -1
    low, high = (start, end) if sign == 1 else (end, start)
    total = 0
    day = low
    while day < high:
        day += dt.timedelta(days=1)
        if is_business_day(day, holidays):
            total += 1
    return sign * total


def fmt(day):
    return f"{day.isoformat()} ({WEEKDAYS[day.weekday()][:3]})"


# ---------------------------------------------------------------- build ----

def resolve_spec(spec):
    """Work out every item's date. Returns a dict ready for output."""
    if not isinstance(spec, dict):
        raise SpecError("The spec must be a JSON object.")
    rules = spec.get("rules") or {}
    base_mode = rules.get("mode", "calendar")
    base_count_start = bool(rules.get("count_start_day", False))
    base_roll = rules.get("if_non_business_day", "none")
    holidays = parse_holidays(rules.get("holidays"))
    confirmed = bool(rules.get("confirmed", False))
    today = parse_date(spec["today"]) if spec.get("today") else None
    default_reminder = spec.get("reminder_days_before")

    raw_items = spec.get("items")
    if not isinstance(raw_items, list) or not raw_items:
        raise SpecError("The spec needs a non-empty 'items' list.")

    by_id = {}
    order = []
    for n, raw in enumerate(raw_items, 1):
        if not isinstance(raw, dict):
            raise SpecError(f"Item {n} must be a JSON object.")
        item_id = str(raw.get("id") or f"item{n}")
        if item_id in by_id:
            raise SpecError(f"Two items share the id '{item_id}'.")
        if not raw.get("name"):
            raise SpecError(f"Item '{item_id}' needs a name.")
        by_id[item_id] = raw
        order.append(item_id)

    resolved = {}
    in_progress = set()

    def resolve(item_id):
        if item_id in resolved:
            return resolved[item_id]
        if item_id in in_progress:
            raise SpecError(f"Items refer to each other in a loop at "
                            f"'{item_id}'.")
        in_progress.add(item_id)
        raw = by_id[item_id]
        out = {
            "id": item_id,
            "name": str(raw["name"]),
            "who": str(raw.get("who") or ""),
            "source": str(raw.get("source") or ""),
            "notes": str(raw.get("notes") or ""),
            "time": str(raw.get("time") or ""),
            "date": None,
            "kind": "not provided",
            "basis": "Not provided",
            "flags": [],
            "reminder_days_before": raw.get("reminder_days_before",
                                            default_reminder),
        }
        if raw.get("date"):
            day = parse_date(raw["date"])
            out["date"] = day
            out["kind"] = "given"
            out["basis"] = "Given" + (f" ({out['source']})"
                                      if out["source"] else "")
            why = describe_non_business(day, holidays)
            if why:
                out["flags"].append(f"falls on {why}")
        elif raw.get("days") is not None and raw.get("from"):
            ref = str(raw["from"])
            if ref not in by_id:
                raise SpecError(f"Item '{item_id}' counts from '{ref}', "
                                "which is not an item id.")
            parent = resolve(ref)
            if parent["date"] is None:
                out["basis"] = (f"Not calculated: '{parent['name']}' has "
                                "no date yet")
            else:
                mode = raw.get("mode", base_mode)
                count_start = bool(raw.get("count_start_day",
                                           base_count_start))
                roll_rule = raw.get("if_non_business_day", base_roll)
                before = bool(raw.get("before", False))
                result, landed, _ = count_days(
                    parent["date"], raw["days"], mode=mode,
                    count_start_day=count_start, before=before,
                    if_non_business_day=roll_rule, holidays=holidays)
                n_days = abs(int(raw["days"]))
                if int(raw["days"]) < 0:
                    before = not before
                out["date"] = result
                out["kind"] = "calculated"
                direction = "before" if before else "after"
                day_word = "day" if n_days == 1 else "days"
                basis = (f"Calculated: {n_days} {mode} {day_word} "
                         f"{direction} {parent['name']} "
                         f"({parent['date'].isoformat()})")
                if count_start:
                    basis += ", start date counted as day 1"
                if result != landed:
                    basis += (f"; moved from {fmt(landed)} to the "
                              f"{roll_rule} business day")
                out["basis"] = basis
                why = describe_non_business(result, holidays)
                if why:
                    out["flags"].append(f"falls on {why}")
                if not confirmed:
                    out["flags"].append("counting rule not confirmed")
        elif raw.get("days") is not None or raw.get("from"):
            raise SpecError(f"Item '{item_id}' needs both 'days' and 'from' "
                            "to be calculated.")
        if out["date"] is not None and today is not None:
            delta = (out["date"] - today).days
            out["days_from_today"] = delta
        in_progress.discard(item_id)
        resolved[item_id] = out
        return out

    for item_id in order:
        resolve(item_id)

    dated = sorted((resolved[i] for i in order if resolved[i]["date"]),
                   key=lambda x: (x["date"], order.index(x["id"])))
    undated = [resolved[i] for i in order if not resolved[i]["date"]]
    return {
        "title": str(spec.get("title") or "Contract to close"),
        "today": today,
        "rules": {
            "mode": base_mode,
            "count_start_day": base_count_start,
            "if_non_business_day": base_roll,
            "holidays": sorted(holidays),
            "confirmed": confirmed,
        },
        "dated": dated,
        "undated": undated,
    }


def relative_label(delta):
    if delta == 0:
        return "today"
    if delta == 1:
        return "tomorrow"
    if delta == -1:
        return "1 day ago"
    if delta > 0:
        return f"in {delta} days"
    return f"{-delta} days ago"


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ").strip()


def to_markdown(result):
    lines = [f"## {result['title']}: timeline", ""]
    today = result["today"]
    header = "| Date | Day | Deadline | Who | Basis | Flags |"
    rule = "|---|---|---|---|---|---|"
    if today:
        header = "| Date | Day | When | Deadline | Who | Basis | Flags |"
        rule = "|---|---|---|---|---|---|---|"
    lines += [header, rule]
    for item in result["dated"]:
        name = item["name"] + (f" (by {item['time']})" if item["time"] else "")
        row = [item["date"].isoformat(), WEEKDAYS[item["date"].weekday()][:3]]
        if today:
            row.append(relative_label(item["days_from_today"]))
        row += [name, item["who"], item["basis"], "; ".join(item["flags"])]
        lines.append("| " + " | ".join(cell(c) for c in row) + " |")
    if today:
        soon = [i for i in result["dated"]
                if 0 <= i["days_from_today"] <= 7]
        lines += ["", f"### Next 7 days (from {today.isoformat()})", ""]
        if soon:
            for item in soon:
                who = f" ({item['who']})" if item["who"] else ""
                lines.append(f"- {fmt(item['date'])}: {item['name']}{who}")
        else:
            lines.append("- Nothing dated in the next 7 days.")
        past = [i for i in result["dated"] if i["days_from_today"] < 0]
        if past:
            lines += ["", "### Already past", ""]
            for item in past:
                lines.append(f"- {fmt(item['date'])}: {item['name']}")
    if result["undated"]:
        lines += ["", "### Not provided", ""]
        for item in result["undated"]:
            extra = "" if item["basis"] == "Not provided" \
                else f" ({item['basis']})"
            lines.append(f"- {item['name']}{extra}")
    r = result["rules"]
    lines += ["", "### Counting rules used", "",
              f"- Mode: {r['mode']} days",
              "- Day 1: " + ("the start date" if r["count_start_day"]
                             else "the day after the start date"),
              "- Weekend or holiday: "
              + {"none": "dates are left where they land",
                 "next": "moved to the next business day",
                 "previous": "moved to the previous business day"
                 }[r["if_non_business_day"]],
              "- Holidays supplied: "
              + (", ".join(d.isoformat() for d in r["holidays"]) or "none"),
              "- Rules confirmed by the user: "
              + ("yes" if r["confirmed"] else
                 "NO. Calculated dates are provisional.")]
    lines += ["", "Check every date against the signed contract and any "
              "amendments. If they differ, the contract wins."]
    return "\n".join(lines) + "\n"


def to_jsonable(result):
    def conv(item):
        out = dict(item)
        out["date"] = item["date"].isoformat() if item["date"] else None
        out["weekday"] = (WEEKDAYS[item["date"].weekday()]
                          if item["date"] else None)
        return out
    return {
        "title": result["title"],
        "today": result["today"].isoformat() if result["today"] else None,
        "rules": dict(result["rules"],
                      holidays=[d.isoformat()
                                for d in result["rules"]["holidays"]]),
        "dated": [conv(i) for i in result["dated"]],
        "undated": [conv(i) for i in result["undated"]],
    }


# ------------------------------------------------------------------ ics ----

def ics_escape(text):
    return (str(text).replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\r\n", "\\n").replace("\n", "\\n"))


def ics_fold(line):
    """Fold a content line at 75 octets, as calendar apps expect."""
    encoded = line.encode("utf-8")
    if len(encoded) <= 75:
        return [line]
    parts = []
    limit = 75
    while encoded:
        chunk = encoded[:limit]
        while True:
            try:
                piece = chunk.decode("utf-8")
                break
            except UnicodeDecodeError:
                chunk = chunk[:-1]
        parts.append(piece if not parts else " " + piece)
        encoded = encoded[len(chunk):]
        limit = 74
    return parts


def reminder_trigger(days_before):
    """9:00 AM local time, the given number of days before an all-day event."""
    hours = int(days_before) * 24 - 9
    if hours > 0:
        return f"-PT{hours}H"
    return f"PT{-hours}H"


def to_ics(result, stamp=None):
    stamp = stamp or dt.datetime.now(dt.timezone.utc).strftime(
        "%Y%m%dT%H%M%SZ")
    title = result["title"]
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0",
             "PRODID:-//Real estate agent skills//Contract to close tracker//EN",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
             "X-WR-CALNAME:" + ics_escape(title)]
    for item in result["dated"]:
        day = item["date"]
        uid_src = f"{title}|{item['id']}|{day.isoformat()}"
        uid = hashlib.sha1(uid_src.encode("utf-8")).hexdigest()[:24]
        summary = f"{item['name']} | {title}"
        desc = [item["basis"]]
        if item["who"]:
            desc.append("Who acts: " + item["who"])
        if item["time"]:
            desc.append("Time stated: " + item["time"])
        if item["notes"]:
            desc.append(item["notes"])
        if item["flags"]:
            desc.append("Flags: " + "; ".join(item["flags"]))
        desc.append("Confirm against the signed contract.")
        lines += ["BEGIN:VEVENT",
                  f"UID:{uid}@contract-to-close-tracker",
                  f"DTSTAMP:{stamp}",
                  f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
                  "DTEND;VALUE=DATE:"
                  + (day + dt.timedelta(days=1)).strftime("%Y%m%d"),
                  "SUMMARY:" + ics_escape(summary),
                  "DESCRIPTION:" + ics_escape("\n".join(desc)),
                  "TRANSP:TRANSPARENT"]
        reminder = item.get("reminder_days_before")
        if reminder is not None and str(reminder) != "":
            try:
                trigger = reminder_trigger(reminder)
            except (TypeError, ValueError):
                raise SpecError("reminder_days_before must be a whole "
                                "number.") from None
            lines += ["BEGIN:VALARM", "ACTION:DISPLAY",
                      "DESCRIPTION:" + ics_escape(summary),
                      f"TRIGGER:{trigger}", "END:VALARM"]
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    folded = []
    for line in lines:
        folded.extend(ics_fold(line))
    return "\r\n".join(folded) + "\r\n"


# ------------------------------------------------------------- commands ----

def cmd_add(args):
    holidays = parse_holidays(args.holidays)
    start = parse_date(args.start)
    result, landed, steps = count_days(
        start, args.days, mode=args.mode,
        count_start_day=args.count_start_day, before=args.before,
        if_non_business_day=args.roll, holidays=holidays)
    n = abs(int(args.days))
    direction = "before" if (args.before != (int(args.days) < 0)) else "after"
    print(f"Start: {fmt(start)}")
    if args.count_start_day:
        day_one = "start date is day 1"
    elif direction == "before":
        day_one = "day 1 is the day before the start date"
    else:
        day_one = "day 1 is the day after the start date"
    print(f"Count: {n} {args.mode} day{'s' if n != 1 else ''} {direction}, "
          + day_one)
    if args.show_steps:
        for number, day in steps:
            print(f"  day {number}: {fmt(day)}")
    if result != landed:
        print(f"Lands on: {fmt(landed)}, "
              f"{describe_non_business(landed, holidays)}")
        print(f"Moved to the {args.roll} business day.")
    print(f"Result: {fmt(result)}")
    why = describe_non_business(result, holidays)
    if why:
        print(f"Note: the result falls on {why}. Check how the contract "
              "treats that.")
    print("Confirm against the signed contract.")


def cmd_weekday(args):
    day = parse_date(args.date)
    print(f"{day.isoformat()} is a {WEEKDAYS[day.weekday()]}.")


def cmd_between(args):
    holidays = parse_holidays(args.holidays)
    start, end = parse_date(args.start), parse_date(args.end)
    n = days_between(start, end, mode=args.mode, holidays=holidays)
    print(f"{fmt(start)} to {fmt(end)}: {n} {args.mode} "
          f"day{'s' if abs(n) != 1 else ''}, not counting the start date.")


def cmd_build(args):
    try:
        with open(args.spec, encoding="utf-8") as handle:
            spec = json.load(handle)
    except OSError as exc:
        raise SpecError(f"Could not open the spec file: {exc}") from None
    except json.JSONDecodeError as exc:
        raise SpecError(f"The spec file is not valid JSON: {exc}") from None
    if args.today:
        spec["today"] = args.today
    result = resolve_spec(spec)
    if args.format == "json":
        print(json.dumps(to_jsonable(result), indent=2))
    else:
        print(to_markdown(result), end="")
    if args.ics:
        with open(args.ics, "w", encoding="utf-8", newline="") as handle:
            handle.write(to_ics(result, stamp=args.stamp))
        print(f"\nCalendar file written: {args.ics} "
              f"({len(result['dated'])} events)")


def cmd_selftest(_args):
    d = dt.date
    none = frozenset()
    # Friday Jan 8 2027 + 10 calendar days = Monday Jan 18.
    assert d(2027, 1, 8).weekday() == 4
    assert count_days(d(2027, 1, 8), 10)[0] == d(2027, 1, 18)
    # Start date counted as day 1 lands one day earlier, a Sunday.
    assert count_days(d(2027, 1, 8), 10, count_start_day=True)[0] \
        == d(2027, 1, 17)
    # ... and rolls to Monday or back to Friday when asked.
    assert count_days(d(2027, 1, 8), 10, count_start_day=True,
                      if_non_business_day="next")[0] == d(2027, 1, 18)
    assert count_days(d(2027, 1, 8), 10, count_start_day=True,
                      if_non_business_day="previous")[0] == d(2027, 1, 15)
    # 3 business days after Friday Jan 8 = Wednesday Jan 13.
    assert count_days(d(2027, 1, 8), 3, mode="business")[0] == d(2027, 1, 13)
    # A listed holiday is skipped.
    hol = frozenset({d(2027, 1, 18)})
    assert count_days(d(2027, 1, 15), 1, mode="business",
                      holidays=hol)[0] == d(2027, 1, 19)
    assert count_days(d(2027, 1, 8), 10, if_non_business_day="next",
                      holidays=hol)[0] == d(2027, 1, 19)
    # Counting backward: 1 day before Friday Feb 19 = Thursday Feb 18.
    assert count_days(d(2027, 2, 19), 1, before=True)[0] == d(2027, 2, 18)
    assert count_days(d(2027, 2, 22), 1, mode="business",
                      before=True)[0] == d(2027, 2, 19)
    # Zero days is the same day. Leap day exists in 2028.
    assert count_days(d(2027, 1, 8), 0)[0] == d(2027, 1, 8)
    assert count_days(d(2028, 2, 28), 1)[0] == d(2028, 2, 29)
    # Between.
    assert days_between(d(2027, 1, 8), d(2027, 2, 19)) == 42
    assert days_between(d(2027, 1, 8), d(2027, 1, 15), mode="business",
                        holidays=none) == 5
    # Build: chained items, undated item, loop detection.
    spec = {"title": "Test", "today": "2027-01-11",
            "rules": {"confirmed": True},
            "items": [
                {"id": "eff", "name": "Effective date",
                 "date": "2027-01-08"},
                {"id": "insp", "name": "Inspection ends", "days": 10,
                 "from": "eff"},
                {"id": "res", "name": "Resolution ends", "days": 5,
                 "from": "insp"},
                {"id": "t", "name": "Title objections"}]}
    out = resolve_spec(spec)
    dates = {i["id"]: i["date"] for i in out["dated"]}
    assert dates["insp"] == d(2027, 1, 18)
    assert dates["res"] == d(2027, 1, 23)
    assert [i["id"] for i in out["undated"]] == ["t"]
    assert "falls on a Saturday" in out["dated"][-1]["flags"]
    try:
        resolve_spec({"items": [
            {"id": "a", "name": "A", "days": 1, "from": "b"},
            {"id": "b", "name": "B", "days": 1, "from": "a"}]})
        raise AssertionError("loop not caught")
    except SpecError:
        pass
    # Calendar file: CRLF endings, folded lines, one event per dated item.
    ics = to_ics(out, stamp="20270101T000000Z")
    assert ics.count("BEGIN:VEVENT") == 3
    assert ics.endswith("END:VCALENDAR\r\n")
    assert all(len(line.encode("utf-8")) <= 75
               for line in ics.split("\r\n"))
    assert reminder_trigger(2) == "-PT39H" and reminder_trigger(0) == "PT9H"
    print("selftest: all checks passed")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Date math and calendar files for a contract-to-close "
                    "timeline. Arithmetic only. Confirm every date against "
                    "the signed contract.")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("add", help="count N days from a start date")
    p.add_argument("--start", required=True)
    p.add_argument("--days", required=True, type=int)
    p.add_argument("--mode", choices=MODES, default="calendar")
    p.add_argument("--count-start-day", action="store_true",
                   help="treat the start date as day 1")
    p.add_argument("--before", action="store_true",
                   help="count backward from the start date")
    p.add_argument("--roll", choices=ROLLS, default="none",
                   help="what to do if the result is a weekend or holiday")
    p.add_argument("--holidays", default="",
                   help="comma-separated dates the contract treats as "
                        "non-business days")
    p.add_argument("--show-steps", action="store_true")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("weekday", help="day of the week for a date")
    p.add_argument("--date", required=True)
    p.set_defaults(func=cmd_weekday)

    p = sub.add_parser("between", help="days from one date to another")
    p.add_argument("--start", required=True)
    p.add_argument("--end", required=True)
    p.add_argument("--mode", choices=MODES, default="calendar")
    p.add_argument("--holidays", default="")
    p.set_defaults(func=cmd_between)

    p = sub.add_parser("build", help="build a timeline from a JSON spec")
    p.add_argument("--spec", required=True)
    p.add_argument("--ics", help="also write a calendar file to this path")
    p.add_argument("--today", help="override the spec's 'today'")
    p.add_argument("--format", choices=("markdown", "json"),
                   default="markdown")
    p.add_argument("--stamp", help=argparse.SUPPRESS)
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("selftest", help="run the built-in checks")
    p.set_defaults(func=cmd_selftest)

    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 2
    try:
        args.func(args)
    except SpecError as exc:
        print(f"Problem: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
