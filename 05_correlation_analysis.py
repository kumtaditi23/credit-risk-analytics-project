import pandas as pd

df = pd.read_csv("clean_credit_risk_dataset.csv")

corr_features = [
    'income','loan_amount','disbursed_amount',
    'emi_amount','credit_score','emi_to_income_ratio','default_flag'
]

corr = df[corr_features].corr()

print("\nCorrelation Matrix")
print(corr)

print("\nTop Risk Indicators (Correlation with Default)")
print(
    corr['default_flag']
    .sort_values(ascending=False)
)
