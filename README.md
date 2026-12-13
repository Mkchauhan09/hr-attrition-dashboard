# Workforce Experience and Retention Intelligence
## IBM HR Analytics - Educational Case Study

This repository contains an interactive HTML dashboard, a sample employee attrition CSV dataset, and supporting analysis code.

### Repository contents
- index.html — interactive dashboard.
- WA_Fn-UseC_-HR-Employee-Attrition.csv — sample dataset (1,470 records, 35 columns).
- analysis/hr_attrition_analysis.py — exploratory analysis using Python, NumPy, Pandas, Matplotlib and Seaborn.
- analysis/sql/hr_attrition_queries.sql — example SQL queries for attrition measures.
- analysis/requirements.txt — Python package dependencies.

### Run the Python analysis
1. Install Python 3.9 or newer.
2. Open a terminal in the repository folder.
3. Install dependencies: pip install -r analysis/requirements.txt
4. Run: python analysis/hr_attrition_analysis.py
5. Find generated CSV summaries and PNG charts in analysis/outputs/.

### Tools demonstrated
- Python for analysis scripting.
- NumPy for numerical operations.
- Pandas for data cleaning, grouping and descriptive statistics.
- Matplotlib and Seaborn for charts.
- SQL for grouped business queries.
- HTML for the interactive dashboard.

### Important project limitations
The dataset is a fictional educational sample commonly used for HR attrition analysis; it is not a live IBM HR database or verified real employee data. The dataset does not specify the currency for MonthlyIncome. The analysis is descriptive: correlations and group differences do not prove causation, and results should not be used to make decisions about real employees.

The dashboard currently contains its own embedded sample data. The CSV and Python analysis are included as supporting project resources; they do not automatically replace the dashboard's embedded data.