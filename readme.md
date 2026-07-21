# 🇪🇹 Ethiopia Digital Financial Inclusion Forecasting System (2025–2027)

> **10 Academy – Artificial Intelligence Mastery | Week 11 Challenge**  
> **Consulting Firm:** Selam Analytics  
> **Stakeholders:** National Bank of Ethiopia (NBE), Development Finance Institutions (DFIs), Telebirr, and Safaricom M-Pesa Ethiopia

---

# 📌 Project Overview

Ethiopia is experiencing rapid growth in digital financial services through platforms such as **Telebirr** and **M-Pesa Ethiopia**. Despite this expansion, financial inclusion has grown more slowly than expected. According to the **World Bank Global Findex 2024**, account ownership increased from **46% in 2021** to only **49% in 2024**, revealing what this project calls the **Digital Financial Inclusion Deceleration Paradox**.

This project develops an end-to-end forecasting system that combines historical financial inclusion indicators with major ecosystem events to forecast Ethiopia's financial inclusion performance for **2025–2027** under multiple scenarios.

The solution includes:

- Exploratory Data Analysis (EDA)
- Data enrichment pipeline
- Event impact modeling
- Scenario-based forecasting
- Interactive Streamlit dashboard
- Strategic recommendations for policymakers

---

# 🎯 Project Objectives

The project aims to:

- Understand the major drivers of financial inclusion in Ethiopia.
- Analyze how national digital finance events affect financial inclusion indicators.
- Forecast **Account Ownership (Access)** and **Digital Payment Usage** through 2027.
- Compare Base, Optimistic, and Pessimistic scenarios.
- Evaluate Ethiopia's progress toward the **National Financial Inclusion Strategy II (NFIS-II)** target of **60% account ownership**.

---

# 📊 Key Research Insights

## 1. Digital Registration ≠ Financial Inclusion

Although mobile money registrations exceeded **65 million**, many users already owned bank accounts and simply connected mobile wallets. The increase in truly new financial inclusion remained relatively modest.

---

## 2. P2P Payments Have Become Mainstream

During 2024, **digital peer-to-peer (P2P) transfers** through EthSwitch exceeded ATM cash withdrawals, signaling a transition toward digital-first financial behavior.

---

## 3. Significant Gender Gap

Financial inclusion remains uneven:

- **Male account ownership:** 56%
- **Female account ownership:** 42%

Women represent the majority of Ethiopia's unbanked adult population, highlighting an important policy priority.

---

## 4. Fayda Digital ID Is a Major Growth Driver

Expansion of **Fayda Digital ID** and e-KYC services is expected to significantly accelerate remote account opening and financial inclusion over the next several years.

---

# 📈 Forecast Results (Base Scenario)

| Year | Account Ownership | 95% Confidence Interval | Digital Payment Usage | NFIS-II Status |
|------|-------------------|-------------------------|----------------------|---------------|
| **2024 (Actual)** | 49.0% | — | 35.0% | Baseline |
| **2025** | 51.8% | 48.9% – 54.7% | 39.5% | In Progress |
| **2026** | 54.6% | 51.4% – 57.8% | 44.0% | Approaching Target |
| **2027** | 57.4% | 53.9% – 60.9% | 48.5% | On Track |

> **Optimistic Scenario:** Ethiopia reaches **62.5% account ownership** in late 2026 due to rapid Fayda Digital ID integration and expanded digital financial services.

---

# 📂 Repository Structure

```text
ethiopia-fi-forecast/
│
├── data/
│   ├── raw/
│   │   ├── ethiopia_fi_unified_data.csv
│   │   └── reference_codes.csv
│   └── processed/
│       └── ethiopia_fi_enriched.csv
│
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_event_impact_modeling.ipynb
│   └── 03_forecasting_access_and_usage.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── enrichment_pipeline.py
│   ├── impact_model.py
│   └── forecaster.py
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── figures/
│
├── data_enrichment_log.md
├── requirements.txt
└── README.md
```

---

# ⚙️ Methodology

The forecasting workflow consists of five major stages:

1. Data Collection
2. Data Cleaning & Enrichment
3. Exploratory Data Analysis (EDA)
4. Event Impact Modeling
5. Scenario-Based Forecasting and Visualization

The forecasting model incorporates:

- Historical financial inclusion indicators
- Digital finance ecosystem events
- Policy interventions
- Confidence interval estimation
- Scenario simulation

---

# 🛠️ Technology Stack

## Programming

- Python 3.10+

## Data Processing

- Pandas
- NumPy

## Machine Learning & Forecasting

- Statsmodels
- Scikit-learn

## Visualization

- Matplotlib
- Seaborn
- Plotly Express

## Dashboard

- Streamlit

---

# 📚 Data Sources

This project combines evidence from multiple trusted sources, including:

- World Bank Global Findex Database (2021 & 2024)
- National Bank of Ethiopia (NBE)
- GSMA State of the Industry Reports
- Fayda National Digital ID Program
- Telebirr
- Safaricom M-Pesa Ethiopia
- EthSwitch Reports

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ethiopia-fi-forecast.git

cd ethiopia-fi-forecast
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Data Enrichment Pipeline

```bash
python src/enrichment_pipeline.py
```

---

## Launch the Dashboard

```bash
streamlit run dashboard/app.py
```

---

# 📊 Dashboard Features

The interactive Streamlit dashboard allows users to:

- Explore Ethiopia's financial inclusion indicators
- Visualize historical trends
- Compare forecast scenarios
- Examine event impacts
- View confidence intervals
- Monitor NFIS-II progress

---

# 📌 Key Deliverables

- ✅ Data enrichment pipeline
- ✅ Exploratory Data Analysis
- ✅ Event impact model
- ✅ Forecasting engine
- ✅ Scenario analysis
- ✅ Interactive dashboard
- ✅ Policy recommendations

---

# 👥 Contributors

**Consulting Team**

**Selam Analytics**

Prepared as part of the **10 Academy Artificial Intelligence Mastery Program (Week 11 Challenge).**

---

# 🙏 Acknowledgments

Special thanks to:

- **10 Academy**
- **Kerod**
- **Mahbubah**
- **Feven**

for their guidance and mentorship throughout the project.

---

# 📄 License

This project was developed for educational and research purposes as part of the **10 Academy AI Mastery Program**.

---

# 🔗 Git Commands

Initialize Git:

```bash
git init
```

Stage all files:

```bash
git add .
```

Commit:

```bash
git commit -m "feat: complete Ethiopia financial inclusion forecasting system"
```

Rename the default branch:

```bash
git branch -M main
```

Add your GitHub repository:

```bash
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Push the project:

```bash
git push -u origin main
```

---

## ⭐ Project Summary

This project demonstrates how data science, event-driven forecasting, and interactive analytics can support evidence-based policymaking for Ethiopia's digital financial transformation. By integrating financial inclusion data with ecosystem events and scenario forecasting, the system provides practical insights for government agencies, financial institutions, and development partners working toward Ethiopia's NFIS-II objectives.