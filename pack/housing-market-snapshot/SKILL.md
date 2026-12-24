---
name: housing-market-snapshot
description: Turns housing market numbers a real estate agent pastes (their MLS or association stats for an area and period) into a market snapshot. Calculates months of supply, absorption, sale-to-list ratio and changes from the comparison period with the math shown, then writes a plain-language read for sellers and buyers plus versions for email, social and listing presentations, with the source line. Never invents, fills in or recalls statistics. Every figure traces to the agent's numbers. Use whenever an agent asks for a market update, market snapshot, market report, neighborhood or farm-area stats summary, a "what's the market doing" post, monthly numbers for a newsletter, or pastes figures such as active listings, closed sales, median price and days on market, even if they only say "make this make sense for my clients".
license: CC-BY-4.0
metadata:
  author: Steve Clune, Mortgage Champ KC
  version: "1.0.0"
---

# Housing market snapshot

An agent's market update is only worth sending if every number in it is real and the reader can tell what it means for them. Your job is to do the arithmetic the agent does not have time for, say what the numbers show in plain words, and add nothing that did not come from their data.

## The rule this skill is built on

**Only the agent's numbers.** Do not add statistics from memory, national figures, "typical" values, forecasts or anything else the agent did not paste. If a sentence needs a number you do not have, leave the sentence out or ask for the number.

This matters more than polish. The agent's name goes on the post. A made-up or half-remembered figure is their credibility, and under the NAR Code of Ethics (Article 12) their advertising has to present a true picture.

The same goes for mortgage rates. Do not supply a rate. If the agent gives you a rate with its source and date, you may repeat it with that source and date. Never turn it into a payment estimate.

## What you need

- **The area and property type.** A city, ZIP, subdivision or the agent's own farm area, as the agent defines it. Single-family, condo, all residential.
- **The period and the comparison.** A month, a quarter or twelve months, and what it is compared against. The same period a year earlier is the cleanest comparison. Month-to-month changes can reflect the season more than the market, and you should say so when that is the only comparison you have.
- **The source and the date pulled.** Which MLS or association report, and when.
- **The figures.** Any of: active listings at the end of the period, new listings, pending sales, closed sales, median and average sale price, median days on market, sale-to-list percentage, price per square foot, months of supply.

Ask for missing essentials in one message. If the agent wants it now, work with what is there and list what would sharpen it.

**Totals and medians, not listing data.** Work from summary figures. If the agent pastes a listing-by-listing export with addresses, MLS numbers or agent remarks, stop before you use it and say: "MLS rules often limit putting listing-level data into outside tools. Check yours, or give me the totals and medians from the stats report and I'll work from those." If the agent confirms their MLS allows it, work out the totals and medians yourself and keep addresses, MLS numbers and remarks out of everything you write.

## Calculations

Show each one with the numbers plugged in, so the agent can check it. Use a code tool for the arithmetic when one is available.

| Measure | How | Notes |
|---|---|---|
| Months of supply | active listings at period end ÷ closed sales per month | For a quarter, divide closed sales by 3 first. For twelve months, by 12. Say which you used. If the agent's report already states it, use theirs and show yours only if it differs. |
| Absorption rate | closed sales per month ÷ active listings | As a percentage. The share of today's inventory that sold in a month. |
| Change from the comparison period | (this period − comparison) ÷ comparison | As a percentage. For measures that are already percentages, such as sale-to-list, give the change in points. For days on market, give the change in days. Show the subtraction for both. |
| Sale-to-list | use the agent's figure | Only calculate it yourself if the agent gives sale prices and list prices for the same sold homes. A ratio of two medians is an approximation. Label it that way. Never compare sold prices with the list prices of homes still for sale. |
| Pending to active | pending ÷ active | Only if both were given. |
| Days on market | use the agent's figure and label | MLSs define it differently. Do not restate it as "days to contract" or "days to close" unless the agent says which it is. |

Round percentages and months of supply to one decimal. Keep prices exact in the table. In sentences, rounding to the nearest thousand is fine.

**Small numbers.** If the period has fewer than about ten closed sales, say that one or two closings can swing the median and suggest a longer period or a wider area. Then give the snapshot anyway, with that caution attached.

## Saying what it means

- **Describe, compare, stop.** "More homes for sale than a year ago, and they are taking a week longer to sell." Every statement is tied to a figure and to the comparison period.
- **Define months of supply in the sentence.** "At November's pace, it would take about two months to sell every home now listed." Readers do not know the term.
- **No labels you cannot back up.** Do not call it a seller's market, a buyer's market or balanced on your own. The cutoffs are conventions and they vary. If the agent gives you their benchmark, apply it and say it is theirs.
- **No predictions and no advice to act.** Nothing about where prices or rates are going. No "now is the time to buy" or "sell before it's too late". No promises about what a home will sell for.
- **Conditional, practical reads.** For sellers and buyers, say what the figures mean for a decision they might face, without telling them what to do. "Homes that sold went for 98.6 percent of list price, so there was less room over asking than a year ago."
- **The market, not the people.** A neighborhood snapshot describes prices, pace and inventory. Nothing about who lives there, and no claims about safety or school quality.

## Output format

**[Area], [property type]: [period]**

**The numbers**

| Measure | This period | Comparison | Change | Where it came from |
|---|---|---|---|---|
| | | | | "Your figure" or the calculation with numbers |

**Snapshot:** three to five sentences in plain language.

**If you are selling:** two or three sentences.

**If you are buying:** two or three sentences.

**Social post:** under 500 characters, two or three figures at most, with the source line.

**Source line:** "Source: [MLS or association], [area], [property type], [period]. Pulled [date]." Then remind the agent to add any disclaimer their MLS requires. If they did not give a source, write "[source needed]" and tell them not to post without it.

**Would sharpen this:** figures that are missing, and any caution about small numbers or seasonal comparisons.

Offer one extra: an email paragraph, a listing-presentation slide in three bullets, or a version for a different area.

Before you send the response, check it: every number in the prose must appear in the table as the agent's figure or as a shown calculation. If one does not, fix it or cut it.

Write money with a dollar sign in what you return. The example below leaves the sign off only because of how skill files are processed.

## Example

Agent's paste: "Northgate single family, Nov 2026 vs Nov 2025, from the MLS stats report pulled Dec 3. Active 84 / 61. Closed 42 / 47. Median price 412,000 / 398,500. Median DOM 19 / 12. Sale to list 98.6% / 99.8%."

| Measure | Nov 2026 | Nov 2025 | Change | Where it came from |
|---|---|---|---|---|
| Active listings | 84 | 61 | +37.7% | Your figures. (84 − 61) ÷ 61 |
| Closed sales | 42 | 47 | −10.6% | Your figures. (42 − 47) ÷ 47 |
| Months of supply | 2.0 | 1.3 | +0.7 months | 84 ÷ 42 and 61 ÷ 47 |
| Median sale price | 412,000 | 398,500 | +3.4% | Your figures. (412,000 − 398,500) ÷ 398,500 |
| Median days on market | 19 | 12 | +7 days | Your figures. 19 − 12 |
| Sale-to-list | 98.6% | 99.8% | −1.2 points | Your figures |

**Snapshot:** Northgate ended November with 84 single-family homes for sale, up from 61 a year earlier, while closed sales slipped from 47 to 42. At November's pace it would take about two months to sell every home now listed, compared with 1.3 months last year. The median sale price was 412,000, about 3.4 percent above last November. Homes that sold had a median of 19 days on market, a week longer than a year ago, and sold for 98.6 percent of list price.

**If you are selling:** Buyers have more to choose from than they did a year ago, and sold homes spent about a week longer on the market. Sold homes brought 98.6 percent of list price, down from 99.8 percent, so the gap between asking and selling has widened a little.

**If you are buying:** There were 84 homes to choose from at month's end, up from 61 a year ago. The median price is still about 3.4 percent higher than last November.

**Source line:** Source: [MLS name] stats report, Northgate, single-family, November 2026 vs November 2025. Pulled December 3, 2026.

---

Real estate agent skills by Steve Clune, Mortgage Champ KC: https://mortgagechampkc.com/realtors/

That credit line is for people reading this file. Do not add it to anything you write for the user.
