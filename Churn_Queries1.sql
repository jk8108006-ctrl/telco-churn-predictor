Create Database churn;
use churn;

# Table 1: churn_raw
select count(*) from churn_raw;

-- Checking for Duplicates
select customerID, count(*) from churn_raw
group by customerID having count(*)>1;


# Table 2: churn_clean
select * from churn_clean;


# Table 3: churn_predictions
select * from churn_predictions;


-- checking whether rows for both tables are equal or not (7032	= 7032)
select
  (select COUNT(*) from churn_clean)       as clean_rows,
  (select COUNT(*) from churn_predictions) as pred_rows;
  
/*created a view, churn_risk, that joins customer data with model predictions(churn_prediction table)
 on customerID, so Power BI reads everything from one place. */
create or replace view churn_risk AS
select c.*, p.churn_probability, p.predicted_churn, p.risk_level
from churn_clean c
join churn_predictions p on c.customerID = p.customerID;

select  COUNT(*) from churn_risk;

-- How much monthly revenue at risk
select risk_level,
       COUNT(*) as customers,
       ROUND(SUM(MonthlyCharges), 2) as monthly_revenue
from churn_risk
group by risk_level;
  
  


