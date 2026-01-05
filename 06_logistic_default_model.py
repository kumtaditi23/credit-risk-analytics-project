# PROGRAM 6 — CREDIT DEFAULT RISK MODEL

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# -----------------------------
# 1) Load Dataset
# -----------------------------
df = pd.read_csv("repayment_status.csv")

print("Dataset Loaded:", df.shape)
print(df.head())

# -----------------------------
# 2) Rename target column if needed
# (Ensures consistent target name)
# -----------------------------
possible_targets = ["Default_Flag", "default_flag", "Default", "Is_Default"]

for col in df.columns:
    if col in possible_targets:
        df.rename(columns={col: "Default_Flag"}, inplace=True)

if "Default_Flag" not in df.columns:
    raise Exception("❌ Target column 'Default_Flag' not found in dataset")

# -----------------------------
# 3) Remove ID / non-useful columns
# -----------------------------
drop_cols = [c for c in df.columns if "ID" in c or "id" in c]
df = df.drop(columns=drop_cols, errors="ignore")

# -----------------------------
# 4) Handle Missing Values
# -----------------------------
df = df.replace("NA", np.nan)
df = df.fillna(df.median(numeric_only=True))

# -----------------------------
# 5) Encode Categorical Columns
# -----------------------------
cat_cols = df.select_dtypes(include="object").columns

le = LabelEncoder()
for col in cat_cols:
    df[col] = le.fit_transform(df[col])

# -----------------------------
# 6) Split Features & Target
# -----------------------------
X = df.drop("Default_Flag", axis=1)
y = df["Default_Flag"]

# -----------------------------
# 7) Train — Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# -----------------------------
# 8) Standardize Numeric Features
# -----------------------------
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# -----------------------------
# 9) Logistic Regression Model
# -----------------------------
model = LogisticRegression(max_iter=500)
model.fit(X_train, y_train)

# -----------------------------
# 10) Predictions
# -----------------------------
y_pred = model.predict(X_test)

print("\nModel Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# -----------------------------
# 11) Feature Importance (Risk Drivers)
# -----------------------------
coeff = pd.DataFrame({
    "Feature": X.columns,
    "Risk_Impact": model.coef_[0]
}).sort_values(by="Risk_Impact", ascending=False)

print("\nTop Risk Driver Features:")
print(coeff.head(10))
