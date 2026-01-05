import pandas as pd

df = pd.read_csv("clean_credit_risk_dataset.csv")

print("\nPortfolio Overview")
print(df[['loan_amount','disbursed_amount','emi_amount','income']].describe())

default_rate = df['default_flag'].mean()*100
print("\nPortfolio Default Rate:", round(default_rate,2), "%")

approval_rate = (df['approval_status']=='Approved').mean()*100
print("Loan Approval Rate:", round(approval_rate,2), "%")
