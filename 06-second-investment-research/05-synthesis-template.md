# 5. Synthesis

## A. Hypothesis scorecard (fill after research)
| # | Hypothesis | Survey evidence (% of non-repeaters) | Interview evidence (P#) | Verdict |
|---|---|---|---|---|
| H1 | No salary-day trigger | Q10 "forgot" + "money used up": __% · Q6 mid/end-month: __% | | ✅ / ⚠️ / ❌ |
| H2 | Early red number | Q10 "low/negative returns": __% · Q8 daily checkers: __% | | |
| H3 | One-and-done mindset | Q10 "already started": __% · Q12 "add when extra money": __% | | |
| H4 | Don't know what next | Q10 "unsure what next": __% · Q5 friend/reel trigger: __% | | |
| H5 | Liquidity worry | Q10 "might need money": __% | | |
| H6 | Set-up friction | Q9 "SIP didn't go through": __% · Q10 "set-up confusing": __% | | |
| H7 | Employer PF covers me | Q10 "PF/tax covers me": __% | | |
| H8 | Trigger faded | Q10 "reason passed": __% · Q5 tax/news trigger: __% | | |

`python analyze_survey.py responses.csv` prints every number above.

## B. Affinity map
Write each interview observation on a sticky note (one fact or quote per note), cluster, then name each cluster as a user need in their words ("I need…"). Keep **what people did** and **what people said** in different colours — gaps between the two are usually the best insight.

## C. Problem Framing Canvas — DRAFT
> Built from hypotheses so you can see the shape. **Replace every line in [brackets] with what you actually found**, and move it into the canvas template shared in Tasks if its boxes differ.

### Look inward
- **What is the problem? (symptoms)** First-job salaried earners (22–27) make one investment and [__% of survey respondents] do not invest again within 30 days, even though they get a salary every month.
- **How are we part of the problem?** The app celebrates the *first* purchase, then shows a portfolio value from day 1; nothing connects the next salary day to the next investment. [Add what you saw on screen.]
- **Why haven't we solved it yet?** We measure activation as "first investment" — the job looks done. Our nudges are generic (market news, new funds), not tied to the user's pay cycle. [Edit.]
- **Our assumptions / biases:** We assume people stop because they lack money or knowledge. [Did research confirm or break this?]

### Look outward
- **Who experiences it?** Salaried 22–27, first job ≤ 3 years, started via [top trigger from Q5].
- **Who else has it?** Tier-2/3 first-timers; students (but their blocker is cash, not habit).
- **Who doesn't have it — and why?** Those who set up a SIP in week 1 ([__%] of respondents) — the decision was made once and then automatic. [Contrast with your 2 "came back" interviewees.]
- **Who has been left out?** People whose SIP/autopay failed silently, and those who decided based on early negative returns. [Edit.]
- **Who benefits if it's solved?** The user (habit + compounding), the platform (AUM, retention), AMCs.

### Reframe
- **Stated another way, the problem is:** [e.g. "New salaried investors treat the first investment as a finish line; nothing turns the next salary day into the next investment, and the one tool that would (SIP) is the step where they drop off."]
- **How might we…** [e.g. "…help a first-job earner turn their first investment into a salary-day habit within their next pay cycle, without it feeling like a commitment they can't undo?"]
