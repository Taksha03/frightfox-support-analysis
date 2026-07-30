# Business Answers

Candidate name:Taksha R Naik
Date:30-07-2026

---

## Q1. Which category or region has the worst SLA breach rate, and what's actually driving it?

After analyzing the data, I found that neither the regions nor the ticket categories stood out as having a significantly worse SLA breach rate. Most of them had breach rates between 63% and 66%, so the performance was fairly similar across those groups.

When I looked at the data by agent, one agent stood out. AGENT_07 had an SLA breach rate of 91.7%, which is much higher than the rest of the team. At the same time, most other agents were also above 60%, so this doesn't seem to be caused by one person alone. It suggests there may also be a broader issue, such as unrealistic SLA targets or limited team capacity.

How I checked it:

Calculated the SLA breach rate for each region.
Calculated the SLA breach rate for each category.
Compared the SLA breach rate across all agents to identify any outliers.

---

## Q2. Is there a relationship between priority and resolution time? Which agent(s) deviate, and by how much?

Answer:

Yes. The data shows that ticket priority is related to resolution time. Critical tickets were resolved the fastest, with a median resolution time of about 5.5 hours, while Low priority tickets took much longer, with a median of around 98.5 hours. This indicates that higher-priority tickets are being handled first, which is expected.

However, AGENT_07 was a clear exception. While the average resolution time for the rest of the team was around 54.6 hours, AGENT_07 averaged 486.9 hours, making them almost 9 times slower than the other agents.

How I checked it:

Calculated the median resolution time for each priority level.
Calculated the average resolution time for each agent.
Compared AGENT_07's performance with the average of the remaining agents.
---

## Q3. Which customer(s) show frequent reopened tickets or low CSAT scores? Agent-driven, category-driven, or something else?

Customers such as CUST_027 and CUST_126 had a high number of reopened tickets and lower CSAT scores compared to other customers.

To understand why, I checked which agents and categories were involved in their tickets. Their tickets were spread across multiple agents and different categories, so there wasn't a single agent or category causing the issue.

Based on this, it looks more like these customers have more complex support needs or a larger number of difficult cases rather than a problem with one particular agent or ticket category.

How I checked it:

Identified customers with the highest number of reopened tickets.
Calculated the average CSAT score for each customer.
Reviewed the distribution of their tickets across agents and categories.

---

## Q4. What data quality issues did you find, and how did you handle them?

Before starting the analysis, I checked the data quality and found a few issues.

I found 15 duplicate ticket records, so I removed the duplicates.
There were 88 tickets with negative resolution times, which are not valid. I removed these records because they would affect the analysis.
Some columns had incorrect data types. I converted the date columns to datetime format and changed the SLA field to a boolean value.
I found some very large resolution times (over 1,900 hours). Instead of removing them, I kept them because they represented actual cases related to AGENT_07's performance.
Around 20% of the tickets had missing CSAT scores and resolution times. After checking, these mostly belonged to Open or Reopened tickets, so I kept them as missing values rather than filling them with defaults.
---

## Q5. If you could track exactly one metric weekly to catch support problems early, what would it be and why?
I would track the number of tickets that have been open for more than 7 days.

This metric helps identify problems before they become bigger issues. If an agent has a growing backlog of old tickets, managers can notice it early and reassign work if needed.

Unlike CSAT scores or SLA breaches, which only show problems after they happen, an aging backlog gives the team a chance to take action before customer satisfaction is affected.
---

## Anything else you'd flag if this were a real dataset at FreightFox?

One thing that stood out to me was the overall SLA breach rate of around 65%. Even after excluding the worst-performing agent, the breach rate is still quite high.

This suggests the issue may not only be individual performance. It could also indicate that the current SLA targets are difficult to achieve or that the support team doesn't have enough resources to meet demand. I would recommend reviewing both the SLA expectations and the team's workload before making any major decisions based only on agent performance.

