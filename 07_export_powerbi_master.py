import pandas as pd

df = pd.read_csv("clean_credit_risk_dataset.csv")

powerbi_cols = [
    'applicant_id','loan_id','gender','employment_type',
    'income','income_group','credit_score','credit_band',
    'loan_amount','loan_term','loan_purpose','approval_status',
    'disbursed_amount','interest_rate','emi_amount',
    'emi_to_income_ratio',
    'emi_due','emi_paid','missed_payments','default_flag'
]

df[powerbi_cols].to_csv("powerbi_credit_risk_dataset.csv", index=False)

print("Saved → powerbi_credit_risk_dataset.csv")
