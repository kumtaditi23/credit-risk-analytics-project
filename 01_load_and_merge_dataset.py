import pandas as pd

# Load tables
applicants = pd.read_csv("applicants.csv")
loans = pd.read_csv("loan_applications.csv")
disb = pd.read_csv("loan_disbursement.csv")
repay = pd.read_csv("repayment_status.csv")

# Merge dataset
df = applicants.merge(loans, on="applicant_id", how="left") \
               .merge(disb, on="loan_id", how="left") \
               .merge(repay, on="loan_id", how="left")

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

df.to_csv("master_loan_risk_dataset.csv", index=False)
print("Saved → master_loan_risk_dataset.csv")
