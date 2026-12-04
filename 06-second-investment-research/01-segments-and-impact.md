# 1. Segments and impact guesstimate

## Where Milestone 1 left off
In Milestone 1 I mapped the business outcome (more long-term, active investors on Groww) to a product outcome: **% of new investors who make a second investment within 30 days**. This milestone asks: *who* among new investors is not coming back, and *why*.

A few facts from the market work shape the segments:
- Young people now dominate new sign-ups: **56 of every 100 new investors in 2025 were under 30**, median age ~28 [R6, R7].
- Groww's base is mostly outside the big metros: **~81% of active users are outside the top-6 cities** [R2].
- Awareness isn't the bottleneck any more: **63% of households know of at least one market product, but only 9.5% invest** [R8].
- Even people who start a SIP drop off: for roughly every 4 SIPs registered in 2025, 3 stopped [R10].

## The four segments
I split new investors by **how money comes in**, because that decides whether a second investment is even possible within 30 days.

| Segment | Who | Usual trigger for the first investment | Typical ticket* | Can they reinvest in 30 days? |
|---|---|---|---|---|
| **A. College students** | 18–22, pocket money or stipend | Reels, finfluencers, friends | ₹100–₹500 | Hardly: no regular income |
| **B. First-job salaried earners** (any city) | 22–28, 0–3 years into a salaried job | First salary, a colleague, tax-proof deadline | ₹1,000–₹5,000 | **Yes**: salary lands every month |
| **C. 28+ first-timers in tier-2/3 cities** | Salaried or small business, often the first in the family to invest | Relative, friend, ads, UPI comfort | ₹500–₹2,000 | Partly: income is there, trust is lower |
| **D. Gig / self-employed** | Delivery, freelance, creators | A good month | ₹500–₹1,000 | Patchy: income is lumpy |

\* My assumptions; replace with Groww data if available.

## Guesstimate
**Impact = new investors in segment × lift in 30-day repeat rate × 12 × monthly amount**

How I got the base number:
- NSE's unique investor base went from **11 crore (Jan 2025) to ~12 crore (Oct 2025)** [R4, R5], so roughly **11–12 lakh new investors a month** at the exchange level.
- Groww holds **~26% of NSE active clients** [R1]. If it wins a similar share of new investors, that's about **3,00,000 new investors a month on Groww**. I'm using 3 lakh. (Assumption: share of new ≈ share of active.)
- Monthly amount for B is anchored to the industry average SIP ticket of roughly ₹2,500–3,000 [R11]; the others are scaled from there by my judgement.

| Segment | Share (assumed) | New / month | Today's 30-day repeat (assumed) | Achievable lift | Extra repeaters / month | Monthly amount | **Extra yearly inflow per monthly cohort** |
|---|---|---|---|---|---|---|---|
| A. Students | 15% | 45,000 | 15% | +8 pp | 3,600 | ₹500 | **₹2.2 Cr** |
| B. First-job salaried | 30% | 90,000 | 30% | +15 pp | 13,500 | ₹3,000 | **₹48.6 Cr** |
| C. Tier-2/3 first-timers 28+ | 40% | 1,20,000 | 20% | +10 pp | 12,000 | ₹1,500 | **₹21.6 Cr** |
| D. Gig / self-employed | 15% | 45,000 | 18% | +6 pp | 2,700 | ₹1,000 | **₹3.2 Cr** |

Over a year of cohorts (×12): **B ≈ ₹583 Cr**, C ≈ ₹259 Cr, D ≈ ₹39 Cr, A ≈ ₹26 Cr of extra investment flowing through Groww.

Why I set the lifts the way I did: A and D are capped by cash, so even a great product can't move them much. B's people *have* the money every month; if they don't come back, the reason is behaviour or friction, which is exactly what a product team can work on.

### What if I'm wrong?
- Halve B's lift to +7.5 pp → still ₹24.3 Cr per cohort, more than C at its full lift.
- C only overtakes B if C's monthly amount goes above ~₹3,400 **or** B's lift falls below ~7 pp.
- If Groww's share of new investors is lower than 26%, every number drops by the same proportion; the ranking doesn't change.

### Why this matters to Groww's revenue
Most of Groww's revenue is broking (84.5% in FY25) [R3], and mutual funds on Groww are direct plans. So the inflow number above is a proxy for **engaged users**, not direct revenue. A user who invests every month keeps opening the app, and that is the user who later tries stocks, ETFs, MTF or other products, which is how Groww earns (this links back to the KPI tree in Milestone 1).

## Decision: focus on **B. First-job salaried earners**
1. **Largest prize per user won back**: predictable salary and about 2× the ticket of segment C.
2. **The gap is fixable by product**: they can invest again; something in the experience or their habits stops them.
3. **It's where the market is going**: most new investors are under 30 [R6].
4. **I can reach them in 2 weeks**: college batchmates, friends' offices, LinkedIn.

C is bigger in headcount and is Groww's core geography [R2], so it's the obvious next segment to study. Its problem is more likely trust than habit, which needs a different research plan.
