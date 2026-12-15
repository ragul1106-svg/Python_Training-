# Telco Customer Churn — Executive Summary Report

## 1. Problem Statement
Customer churn directly reduces recurring subscription revenue and increases acquisition costs. The goal of this analysis is to identify the key drivers of churn among telecom subscribers and recommend actionable retention strategies.

## 2. Dataset Overview
- **Source:** IBM Telco Customer Churn (`telco_customer_churn.csv` -> `clean_data.csv`)
- **Size:** 7,043 unique customers across 21 original attributes (plus `ChurnFlag`).
- **Cleaning:** Converted `TotalCharges` to numeric (`float64`), filled 11 missing values (all `tenure == 0` new accounts) with `0.0`, trimmed whitespace, verified 0 duplicates and 0 IQR outliers.

## 3. Three Key Insights
1. **Month-to-month contracts drive the majority of churn:** Month-to-month subscribers churn at **42.7%**, compared to **11.3%** for one-year contracts and **2.8%** for two-year contracts.
2. **The first 12 months are the highest-risk window:** Churn is **47.4%** for customers with `0–12` months tenure and drops steadily to **6.6%** for customers with `61–72` months tenure.
3. **High monthly charges and lack of add-on support increase churn:** Churned customers pay higher median monthly charges (especially on Fiber optic plans), while customers without `OnlineSecurity` or `TechSupport` churn at roughly **41.7%** vs **14.6%–15.2%** for those with add-on protection.

## 4. Two Recommendations
1. **Incentivize Annual Contract Upgrades at Onboarding:** Offer a 10%–15% discount or 1 free month to convert high-risk Month-to-month subscribers (especially in months 1–6) into One-year or Two-year plans.
2. **Bundle `OnlineSecurity` and `TechSupport` with Fiber Optic Plans:** Including security and tech support as a low-cost introductory bundle for Fiber optic customers addresses both price sensitivity and service stickiness.

## 5. Limitations
- The dataset is a static snapshot without timestamps, seasonality, or competitor pricing data.
- Customer satisfaction scores, support ticket counts, and network outage logs are not included, so causal drivers behind Fiber optic churn cannot be fully isolated.

---

## 5-Minute Presentation Outline
1. **Minute 1 (Question):** Why are 26.5% of telecom customers churning, and which segments are most at risk?
2. **Minutes 2–4 (3 Charts):**
   - *Chart 1 (`1_churn_by_contract_bar.png`):* Contract type gap (42.7% vs 2.8%).
   - *Chart 2 (`4_churn_by_tenure_line.png`):* First-year churn cliff (47.4% in 0–12m).
   - *Chart 3 (`2_monthly_charges_histogram.png`):* High-charge cluster ($70–$105/month).
3. **Minute 5 (Recommendation):** Target Month-to-month + Fiber optic customers in their first 12 months with annual contract incentives and bundled TechSupport/OnlineSecurity.
