# Telco Customer Churn Prediction

End-to-end project: MySQL → pandas → XGBoost → Power BI → Streamlit.

Live app: https://telco-churn-predictor-k3vj8rdvpbtrp3c8jrghgk.streamlit.app/

## Problem
Identify which telecom customers are likely to churn, so a retention team can act early.

## Workflow
CSV → MySQL (load, SQL EDA) → pandas (cleaning, feature engineering) →
models (Logistic Regression, Random Forest, XGBoost) → predictions saved to MySQL →
Power BI dashboard → Streamlit app


## Power BI Dashboard

![Customer Churn Dashboard](powerbi_screenshots/dashboard_1.png)

![Customer Churn Dashboard](powerbi_screenshots/dashboard_2.png)


 Dashboard 1: Developed a Power BI dashboard to analyze customer churn patterns, visualize high-risk customer segments, 
              track churn probability across service, tenure, and payment categories, and monitor monthly revenue at risk.

Dashboard 2: This dashboard identifies and prioritize high-risk customers based on churn probability, contract type, tenure, and monthly charges, 
             with interactive slicers for customer segmentation and targeted retention analysis.

## Key insights
1. High Churn Risk: Out of approximately 7,032 customers, around 2,000 are identified as high-risk customers,
                    representing approximately 28.4% of the customer base.
2. Revenue at Risk: The business has approximately 126.51K in monthly revenue at risk, highlighting the 
                    financial impact of potential customer churn.
3. Contract Analysis: Month-to-month customers appear frequently among the highest-risk customers, 
                      suggesting a potential relationship between flexible contracts and churn risk.
4. High-Risk Customers: Several customers in the displayed priority list have churn probabilities of approximately 0.70, 
                        indicating a need for targeted retention strategies.

## Model results (5-fold cross-validation)
| Model               | ROC-AUC |   F1  |
|---------------------|---------|-------|
| Logistic Regression |  0.845  | 0.623 |
| XGBoost             |  0.843  | 0.625 |

Both performed almost equally. Random Forest scored lowest in the initial comparison.

## Limitations
- Scores are class-weighted risk scores, best used for ranking customers, not as exact probabilities.
- `TotalCharges` in the app is estimated as tenure x monthly charges.


## Tech stack
MySQL, Python (pandas, scikit-learn, XGBoost), Power BI, Streamlit

## Dataset
Telco Customer Churn (Kaggle, blastchar)