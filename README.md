# Real estate agent skills for Claude

Eight open source skills that teach Claude the jobs a real estate agent does every week. One job per skill: write the listing, check the copy for Fair Housing problems, prep the buyer meeting, line up the offers, track the contract dates, write the follow-up, explain the market, and get a loan scenario ready for a lender.

They run inside your own Claude. You ask the way you normally would. Claude picks up the right skill.

## The eight skills

| Skill | What it does |
|---|---|
| `listing-description-writer` | Writes MLS remarks from your notes, sized to your character limit, with a Fair Housing check built in and a verify-before-publishing list. |
| `fair-housing-review` | Screens any marketing text phrase by phrase: Change it, Check it or Fine, with the reason, the source and a rewrite. |
| `buyer-consultation-prep` | Builds a one-page plan for a first buyer meeting: agenda, questions for that buyer, answers to the hard questions, and the recap. |
| `offer-comparison-sheet` | Puts multiple offers side by side using their own terms, with escalation math and a net estimate from your numbers. It does not pick a winner. |
| `contract-to-close-tracker` | Turns the dates in your contract into a timeline, a next-7-days list, client messages and a calendar file. Every date comes from you. |
| `open-house-sphere-follow-up` | Reads a sign-in sheet, sorts people by what they said, and writes a specific first text for each one plus a short plan. |
| `housing-market-snapshot` | Turns the numbers you paste into a market update with the math shown. It never invents a statistic. |
| `loan-scenario-precheck` | Gets a buyer's financing facts lender-ready and points agents with Kansas or Missouri properties to Champ Check. Not a loan approval or pre-qualification. |

## Add a skill to Claude

These steps follow Anthropic's help article [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), checked December 23, 2026. Claude's menus change. If your screen looks different, go by the article.

Anthropic's article says skills work on every Claude plan it lists, including the entry-level one, and that they need code execution turned on.

1. **Turn on code execution.** Go to Settings > Capabilities and switch on "Code execution and file creation". The newer settings layout calls it "Create and edit files". On Team and Enterprise plans, an owner controls this under Organization settings > Plugins & skills.
2. **Get the file.** In the `dist` folder, pick the skill you want, for example `listing-description-writer.skill`. A `.skill` file is a ZIP archive that holds the skill's folder, which is the format Claude asks for.
3. **Upload it.** In Claude, click **Plugins** in the sidebar, or go to [claude.ai/plugins](https://claude.ai/plugins). Click **Add**, then **Upload plugin**, and choose the file. If the menu shows **Upload skill**, use that. The skill appears under **Your plugins**.
   If your sidebar still shows **Customize**: go to Customize > Skills, click **+**, then **+ Create skill**, then **Upload a skill**.
4. **Check that it is on.** Open [your skills list](https://claude.ai/customize/skills/yours) and make sure the skill's switch is on.
5. **Use it.** Start a chat and ask for the job in plain words. If Claude does not pick up the skill, name it: "Use the listing description skill."

If the upload box will not take a `.skill` file, change the file ending to `.zip` and upload that. The contents are the same. Anthropic's guide to [creating custom skills](https://claude.com/docs/skills/how-to) covers the file formats.

### All eight at once

`dist/real-estate-agent-skills.zip` is the whole pack built as a plugin, so one upload adds all eight skills. Use the same menu: **Plugins** > **Add** > **Upload plugin**. Anthropic's [plugin docs](https://claude.com/docs/plugins/overview) explain how plugin uploads work.

## What to say

- "Write the MLS remarks for this one. Limit is 1,000 characters. Here are my notes: ..."
- "Check this Facebook post for Fair Housing before I put it up: ..."
- "I'm meeting first-time buyers Thursday for 45 minutes. Help me get ready."
- "Three offers came in on Elm Street. Build the comparison for my seller."
- "We're under contract. Here are the dates from the contract: ..."
- "Here's a photo of today's sign-in sheet. Write the follow-up."
- "Here are November's numbers for my farm area. Make a market update."
- "I've got a self-employed buyer I can't read. What does a lender need to know?"

## What stays out of the chat

- Social Security numbers, dates of birth, account numbers, bank statements, pay stubs, loan documents and wire instructions.
- Clients' full names. First names are enough.
- Listing-by-listing MLS exports, unless your MLS's rules allow it. The market skill works from totals and medians.

Follow your office's policy on AI tools.

## What these skills are not

- **Not legal advice.** The Fair Housing skills are screening aids. State and local rules can go further than the sources they use. The sources are listed in [`pack/fair-housing-review/references/fair-housing-reference.md`](pack/fair-housing-review/references/fair-housing-reference.md).
- **Not a substitute for the contract.** The tracker works only from dates you supply. Confirm every one against the signed contract.
- **Not a loan decision.** The loan skill never says a buyer qualifies and gives no rates or payments.
- **Not the publisher.** You decide what goes out under your name and license.

## Who made this

Steve Clune is a Kansas City loan officer with Nexa Lending. Kansas City native, 9 years of mortgage experience, licensed in Kansas and Missouri. Local, and happy to meet in person, by phone or online. He built [Champ Check](https://check.mortgagechampkc.com/), a 2-minute buyer scenario check for KC agents. No credit pull, no SSN. Not a loan approval or pre-qualification.

Steve Clune, NMLS 2798604 | Nexa Lending, NMLS 1660690 | Licensed in Kansas and Missouri | Equal Housing Opportunity | Call or text 913.521.8550

More for agents: https://mortgagechampkc.com/realtors/

This pack is not affiliated with or endorsed by Anthropic, HUD or the National Association of REALTORS. REALTOR is a registered trademark of the National Association of REALTORS.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). Use it, share it, change it. Give credit with this line and link:

[Real estate agent skills by Steve Clune, Mortgage Champ KC](https://mortgagechampkc.com/realtors/)

Details are in [LICENSE.md](LICENSE.md).
