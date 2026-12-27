# Bank Customer Churn Analysis — Project 2

**Business question:** Which customers leave the bank, and why?

**Data:** 10,000 bank customers (public Churn Modelling dataset), 14 columns — credit score, geography, gender, age, tenure, balance, number of products, credit card, active member, salary, and `Exited` (1 = left, 0 = stayed). Data check: no missing values, no duplicates.

**Tools:** Python (Pandas, Matplotlib) in Jupyter. `groupby` used as the code version of PivotTables.

## Files
- `churn_project.ipynb` — step-by-step learning notebook (start here)
- `analysis.py` — the full script version; saves 4 charts to `charts/`
- `data/bank_churn.csv` - anonymised dataset, surnames and customer IDs removed

## Key findings (all verified by running the analysis)
1. **20.37%** of customers left the bank — 2,037 of 10,000.
2. **Germany churns at 32.44%**, about double France (16.15%) and Spain (16.67%).
3. **Women leave more than men** — 25.07% vs 16.46%.
4. **Two products is the safe zone:** churn is 27.71% with 1 product but only 7.58% with 2. Customers with 3–4 products show very high churn (82.71%, 100%) but on tiny counts (266 and 60 customers), so that needs care.
5. **Inactive members leave almost twice as much** — 26.85% vs 14.27% for active members.
6. **Age 51–60 is the highest-risk group** at 56.21%; ages 18–30 are lowest at 7.52%. Average age of leavers: 44.8 vs 37.4 for stayers.
7. **The bank is losing richer customers** — leavers held an average balance of 91,109 vs 72,745 for stayers.
8. **What does NOT matter:** credit card ownership (20.18% vs 20.81% churn) and tenure — churn stays near 20% from year 0 to year 10, so loyalty alone does not protect the bank.

## Resume bullets (truthful, from the numbers above)
- Analysed 10,000 bank customer records in Python (Pandas) to identify churn drivers; found an overall churn rate of 20.37%.
- Used group-by analysis to show Germany churns at ~2× the rate of France/Spain, inactive members churn at 26.9% vs 14.3% for active members, and customers holding 2 products churn least (7.6%).
- Built charts in Matplotlib and summarised 8 findings, including that departing customers held higher average balances (91,109 vs 72,745) — a revenue-risk insight for retention.

## Interview line
"During my bank internship I saw customers closing accounts. In this project I analysed 10,000 customer records to find who leaves and why — the biggest signals were geography, inactivity, holding only one product, and age above 50. Tenure and credit cards made almost no difference."

## How to run
Install pandas and matplotlib, then run `python analysis.py`. Charts are saved in the `charts` folder.
