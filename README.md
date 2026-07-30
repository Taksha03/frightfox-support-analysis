# FreightFox Customer Support Analytics 📊

## 📌 Project Overview
This repository contains my submission for the FreightFox Data Analyst assignment. 
The objective of this project is to analyze ticket-level customer support data to identify SLA bottlenecks, evaluate agent performance, and resolve data quality issues.

**Live Dashboard:** [https://frightfox-support-analysis-kcmwdtg9vxvyl5smfefxvv.streamlit.app/]

## 🚀 Key Business Findings
- **Systemic SLA Breaches:** The overall SLA breach rate is ~65%, uniformly distributed across all categories and regions.
- **Agent Deviation:** AGENT_07 is an extreme outlier, taking an average of 486.9 hours to resolve tickets (8.9x slower than the team average of 54.6 hours) and breaching SLAs 91.7% of the time.
- **Account-Level Issues:** Customers with the worst CSAT and highest reopen rates (like CUST_027 and CUST_126) have issues spread across multiple agents and categories, indicating structural account-level complexities rather than isolated agent errors.

## 🛠️ Tech Stack
- **Python:** Data cleaning and analysis (Pandas)
- **Visualization:** Plotly Express
- **Dashboard:** Streamlit

## 📁 Repository Structure
- `data/customer_tickets.csv` : Raw dataset
- `app.py` : Streamlit dashboard code (includes data cleaning pipeline)
- `BUSINESS_ANSWERS.md` : Detailed answers to the 5 business questions
- `requirements.txt` : Python dependencies for deployment
- `README.md` : Project documentation and setup guide

## 💻 How to Run Locally
1. Clone this repository:
   ```bash
   git clone <your-github-repo-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd customer_tickets
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit dashboard:
   ```bash
   streamlit run app.py
   ```

## 🌍 Deployed Dashboard Instructions
The dashboard is deployed on Streamlit Community Cloud and can be accessed directly at the **Live Dashboard** link above. No installation or setup is required to view the live analytics.
