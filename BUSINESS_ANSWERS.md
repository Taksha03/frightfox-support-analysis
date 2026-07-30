# Business Answers

**Candidate name:** [Your Name]
**Date:** 29 July 2026

---

## Q1. Which category or region has the worst SLA breach rate, and what's actually driving it?

**Answer:**
Neither region nor category is driving the worst SLA breach rates—they all hover uniformly around a 63%–66% breach rate. The real driver is **AGENT_07**, who has a massive 91.7% breach rate. However, because every other agent still sits above a 60% breach rate, there is also a systemic issue at play (e.g., SLAs are too strict, or the team is understaffed).

**How you checked it (query/method):**
Aggregated SLA breach rates by Region and Category to confirm uniformity. Then, aggregated SLA breach rates by Agent, which revealed AGENT_07's 91.7% failure rate compared to the ~63% average for the rest of the team.

---

## Q2. Is there a relationship between priority and resolution time? Which agent(s) deviate, and by how much?

**Answer:**
Yes, there is a strict relationship between priority and resolution time. The system works as intended: Critical tickets resolve in a median of 5.5 hours, scaling linearly up to 98.5 hours for Low priority tickets.
However, **AGENT_07** massively deviates from this pattern. While the rest of the team averages 54.6 hours per ticket, AGENT_07 averages 486.9 hours — making them **8.9x slower** than their peers.

**How you checked it (query/method):**
Calculated median resolution time grouped by Priority to observe the linear relationship. Calculated mean resolution time for AGENT_07 vs. the rest of the team to quantify the deviation.

---

## Q3. Which customer(s) show frequent reopened tickets or low CSAT scores? Agent-driven, category-driven, or something else?

**Answer:**
Customers like **CUST_027** (frequent reopens and low CSAT) and **CUST_126** (highest ticket volume and high reopens) are the most problematic.
When we drill into their ticket history, their issues are spread across almost all agents and all categories. Therefore, their bad experience is **neither agent-driven nor category-driven — it is an account-level problem.** These are likely massive enterprise clients with complex supply chains, generating a high volume of difficult tickets that the standard support process struggles to handle.

**How you checked it (query/method):**
Identified top customers by reopened ticket count and lowest average CSAT scores. Filtered for the worst offenders (e.g., CUST_126) and ran value counts on their tickets by Category and Agent to rule out isolated bottlenecks.

---

## Q4. What data quality issues did you find, and how did you handle them?

**Answer:**
I performed a systematic data quality assessment and found several critical issues:
1. **Duplicate Records:** Found 15 perfectly duplicated `ticket_id`s. *Handled:* Dropped duplicates, keeping the first occurrence.
2. **System Calculation Errors:** Found 88 tickets with negative `resolution_time_hours` (an impossibility). *Handled:* Removed these rows entirely as they corrupt time-based metrics.
3. **Data Type Errors:** Dates were stored as text, and `sla_breached` as Yes/No strings. *Handled:* Converted to datetime and boolean for accurate mathematical aggregation.
4. **Extreme Outliers:** Found 172 tickets taking up to 1,900+ hours to resolve. *Handled:* Kept them to discover they were entirely driven by a single underperforming agent (AGENT_07).
5. **Expected Missing Values:** ~20% of tickets lacked CSAT and resolution times. *Handled:* Kept as NaNs, confirming they map perfectly to Open/Reopened tickets that haven't received a survey yet.

---

## Q5. If you could track exactly one metric weekly to catch support problems early, what would it be and why?

**Answer:**
If I could track exactly one metric weekly, it would be the **Aging Backlog (Count of Tickets Open > 7 Days)**.

**Why:**
1. **It catches rogue agents early:** An agent like AGENT_07 taking 80+ days to resolve a ticket would immediately light up on this report by week 2, rather than hiding in an 'Average Resolution Time' metric.
2. **It is a leading indicator:** CSAT and SLA Breach Rates are 'lagging' indicators—they tell you a failure already happened. Tracking the aging backlog allows managers to intervene, reassign tickets, and salvage the customer relationship **before** the ticket results in an SLA breach or a 1-star CSAT.

---

## Anything else you'd flag if this were a real dataset at FreightFox?
The overall SLA breach rate across the entire company is ~65%. Even ignoring the worst agent, the team is failing SLAs on 6 out of 10 tickets. This strongly suggests that the SLA targets promised to customers are mathematically impossible with current staffing levels or system processes, and need to be renegotiated or operationally overhauled.
