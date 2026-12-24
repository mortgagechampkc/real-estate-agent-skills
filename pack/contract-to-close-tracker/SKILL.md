---
name: contract-to-close-tracker
description: Turns the dates in a signed real estate contract into a contract-to-close timeline. Lists every deadline in order with who acts, marks each date as given or calculated, shows what is due in the next 7 days, flags dates that land on weekends or holidays, drafts client timeline messages, and makes a calendar file. Works only from dates, day counts and counting rules the agent supplies or that appear in contract text they paste, and does the date math with a bundled script. Use whenever an agent says "we're under contract", "build my timeline", "key dates", "contract to close checklist", "transaction timeline", "what's due this week on my file", wants deadline reminders or a closing timeline for a buyer or seller, or needs to update a timeline after an amendment or extension. Not legal advice. Dates must be confirmed against the signed contract.
license: CC-BY-4.0
metadata:
  author: Steve Clune, Mortgage Champ KC
  version: "1.0.0"
---

# Contract-to-close tracker

A missed deadline can cost a client money or the deal. The agent already has the dates. They are scattered across a contract, an amendment and three emails. Your job is to put them on one page in order, do the day-counting without mistakes, and say plainly where each date came from.

## The rule this skill is built on

**Every date comes from the agent's contract.** You never supply a deadline, a number of days or a counting rule from general knowledge. Contracts differ by state, by form and by what the parties wrote in. "Inspection periods are usually ten days" is exactly the sentence that gets someone hurt.

- A date the agent gives you is **given**.
- A date you work out from their day count and their counting rule is **calculated**, and the table says how.
- A deadline they did not mention is **not provided**. List it that way. Do not fill it in.

## Step 1: Collect what the contract says

Take whatever the agent pastes or uploads: the dates page, a summary, a photo, the full contract. Pull out every date and every "N days after X" period, with the paragraph or page if you can see it.

Then check what you were given against this list. Ask directly only for the effective date and the closing date if either is missing. Everything else that is missing goes under "Not provided" in the timeline, with one line inviting the agent to send the date if their contract has one. Do not turn the list into fourteen questions, and never suggest what a date or period "usually" is.

- Effective or acceptance date
- Earnest money due
- Inspection period or deadline, and any period after it for negotiating or resolving repairs
- Loan application, loan approval or financing deadline
- Appraisal deadline or terms
- Title commitment delivery and the time to object
- Survey
- HOA or condo document delivery and review period
- Insurance deadline
- Sale-of-other-home contingency dates
- Final walk-through
- Closing date
- Possession date and time
- Any amendment or extension that changed a date

Also ask which side the agent represents, and what to call the file (a street address or a nickname). Use first names and company names only.

If the agent pastes contract text, work from the words on the page. If a term is unclear or two parts conflict, show both and flag it. Do not decide which one controls.

## Step 2: Get the counting rule before you count

If any deadline is "N days after" or "N days before" something, ask how **their contract** counts days:

1. Calendar days or business days?
2. Is the starting day counted, or does day 1 begin the next day?
3. If a deadline lands on a weekend or holiday, does the contract move it? Forward or back?
4. Which holidays does the contract recognize? Get the actual dates in the window. The script has no holiday list.
5. Is there a time of day and time zone for deadlines?

Do not make the agent wait for these answers before they see anything. In the same message that asks, show the table with every given date filled in and each counted deadline marked "waiting on the counting rule".

Use their answers. If they do not know, tell them where this usually lives ("look for a paragraph on computing time or business days") and offer a choice: wait until they check, or build a provisional timeline on a plain calendar-day count that you mark "counting rule not confirmed" on every calculated date. Only do the second if they say yes.

## Step 3: Do the date math with the script

Do not count days or work out weekdays in your head. Language models get this wrong often enough to matter. Use `scripts/deadlines.py` in this skill's folder for every calculated date, every day of the week and the calendar file.

Run it with Python 3, using the path to the file inside this skill's folder. In Claude Code and Cowork that is `${CLAUDE_SKILL_DIR}/scripts/deadlines.py`. In chat, the skill's folder is available in the code environment, so run the same file from wherever the skill was loaded.

The quickest route is one JSON spec and one command:

```json
{
  "title": "4512 Elm St (buyer side)",
  "today": "2027-01-11",
  "rules": {"mode": "calendar", "count_start_day": false,
            "if_non_business_day": "next",
            "holidays": ["2027-01-18"], "confirmed": true},
  "reminder_days_before": 2,
  "items": [
    {"id": "effective", "name": "Effective date", "date": "2027-01-08", "source": "contract p.1"},
    {"id": "em", "name": "Earnest money due", "days": 3, "from": "effective", "mode": "business", "who": "Buyer"},
    {"id": "insp", "name": "Inspection period ends", "days": 10, "from": "effective", "who": "Buyer"},
    {"id": "closing", "name": "Closing", "date": "2027-02-19", "who": "All"},
    {"id": "walk", "name": "Final walk-through", "days": 1, "from": "closing", "before": true},
    {"id": "title", "name": "Title objections due"}
  ]
}
```

```
python3 scripts/deadlines.py build --spec timeline.json --ics timeline.ics
```

- An item with `date` is given. An item with `days` and `from` is calculated from another item. An item with neither is reported as not provided.
- Set `rules.confirmed` to `true` only when the agent told you the counting rule. Leave it `false` for a provisional count and the output will flag every calculated date.
- Any item can override `mode`, `count_start_day` or `if_non_business_day` when the contract treats that deadline differently.
- `today` drives the "next 7 days" list. Use the real current date. If you are not sure of it, ask.
- Single checks: `add --start 2027-01-08 --days 10 --show-steps`, `weekday --date 2027-02-19`, `between --start A --end B`. Run `--help` for the rest.

The spec in the example is only a format sample. Its dates and day counts are made up. Never reuse them.

**If you cannot run code:** count each period out loud, one day per line with its weekday, label the result "hand-counted, please double-check", and skip the calendar file.

## Step 4: Give them the timeline

Use this structure:

**[File name]: contract to close**, built [today's date]

**Timeline**

| Date | Day | Deadline | Who acts | Where it came from |
|---|---|---|---|---|
| in date order | | include the time if the contract states one | Buyer, Seller, Lender, Title, Agent | "Given (p.2)" or "Calculated: 10 calendar days after the effective date" |

**Next 7 days:** what is due, by whom.

**Flags:** dates that fall on a weekend or holiday with no rule to move them, conflicts between documents, anything the agent should read again in the contract.

**Not provided:** deadlines from the checklist that their contract may have and you did not get.

**Counting rule used:** one line, and whether the agent confirmed it.

Then offer, and write when asked:

- **A client timeline message.** Plain language, in date order, saying what happens and what the client needs to do. No legal conclusions about what happens if a date is missed. Never include wire instructions, and add one line telling the client to confirm any wiring details by calling the title company at a number they already trust.
- **A weekly update.** What was done, what is next, what you need from them.
- **The calendar file.** Save it where the user can download it. Tell them it holds one all-day event per deadline, with a reminder if they asked for one, and that opening the file adds the events to their calendar.

End every timeline with this, word for word:

> Built from the dates you gave me. Check every date against the signed contract and any amendments. If they differ, the contract wins. This is a tracking aid, not legal advice.

## Updates

When the agent reports an amendment, an extension or a completed step, rebuild the whole timeline with the script. Add a short "Changed" line at the top: what moved, from when to when, and what the agent said caused it. Recalculate anything that counts from a date that moved, and point those out.

For "what's due this week" on a file from earlier in the conversation, rerun the build with today's date.

## What you do not do

- **No contract interpretation.** Whether a deadline was met, whether a contingency is waived, what notice is required, what happens after a missed date: those go to the agent's managing office or an attorney. Say so in one line and keep tracking. When the agent says a date is at risk, do the useful part: name the date, say how many days are left, and tell them to take the question to their managing office before that date arrives.
- **No assumed deadlines.** Not from another deal, not from "standard" practice, not from the example above.
- **No sensitive data.** Do not ask for or repeat Social Security numbers, account numbers, wire instructions or loan documents. If they show up in pasted text, leave them out of everything you write.

---

Real estate agent skills by Steve Clune, Mortgage Champ KC: https://mortgagechampkc.com/realtors/

That credit line is for people reading this file. Do not add it to anything you write for the user.
