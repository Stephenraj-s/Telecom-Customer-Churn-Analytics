import pandas as pd
df = pd.read_csv("Data/Raw/Telco-Customer-Churn.csv")


print("\n--- Before Conversion ---")
print(df["TotalCharges"].dtype)

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print("\n--- Missing Values ---")
print(df.isnull().sum())


print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())


print("\n--- Duplicate Customer IDs ---")
print(df["customerID"].duplicated().sum())

print("\n--- Data Types After Conversion ---")
print(df.dtypes)


missing_rows = df[df["TotalCharges"].isna()]

print(
    missing_rows[
        ["customerID", "tenure", "MonthlyCharges", "TotalCharges"]
    ].to_string(index=False)
)

condition = (
    df["TotalCharges"].isna()
    & (df["tenure"] == 0)
)

df.loc[condition, "TotalCharges"] = 0

print("Remaining missing values:")
print(df["TotalCharges"].isna().sum())

print("\n--- After cleaning values ---")
print(df.isnull().sum())

print("\n---Customer Churn Count---")
print(df["Churn"].value_counts())

print("\n--- churn percentage ---")
churn_percentage = (
    df["Churn"].value_counts(normalize=True) * 100
).round(2)
print(churn_percentage)


total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()

churn_rate = (
    churned_customers / total_customers
) * 100

print("Total customers:", total_customers)
print("Churned customers:", churned_customers)
print("Churn rate:", round(churn_rate, 2), "%")


print("\n---Churn count by contract---")
contract_counts = pd.crosstab(
    df["Contract"],
    df["Churn"]
)
print(contract_counts)

print("\n---Churn percentage by contract---")

contract_percentage = (
    pd.crosstab(
       df["Contract"],
       df["Churn"],
       normalize="index"
    ) * 100
).round(2)
print(contract_percentage)
# Group customers by tenure
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 months",
        "13-24 months",
        "25-48 months",
        "49-72 months"
    ]
)

print("\n--- Customers by Tenure Group ---")
print(df["TenureGroup"].value_counts().sort_index())


print("\n--- Churn Count by Tenure Group ---")

tenure_counts = pd.crosstab(
    df["TenureGroup"],
    df["Churn"]
)

print(tenure_counts)

print("\n--- Churn Percentage by Tenure Group ---")

tenure_percentage = (
    pd.crosstab(
        df["TenureGroup"],
        df["Churn"],
        normalize="index"
    ) * 100
).round(2)

print(tenure_percentage)

print("\n---Average Monthly charges by chrun---")

average_charges = (
    df.groupby("Churn")["MonthlyCharges"]
    .mean()
    .round(2)
    )
print(average_charges)


df["ChargesGroup"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 35, 65, 90, 120],
    labels=[
        "Low",
        "Medium",
        "High",
        "Very High"
    ],
    include_lowest=True
)

print("\n--- Customer Count by Charges Group ---")
print(df["ChargesGroup"].value_counts().sort_index())

print("\n--- Churn Count by Charges Group ---")

print(pd.crosstab(
    df["ChargesGroup"],
    df["Churn"]
))

print("\n--- Churn Percentage by Charges Group ---")

charges_churn_percentage = (
    pd.crosstab(
        df["ChargesGroup"],
        df["Churn"],
        normalize="index"
    ) * 100
).round(2)

print(charges_churn_percentage)


import matplotlib.pyplot as plt
from pathlib import Path

# Calculate churn percentage by contract type
contract_churn_rate = (
    df.assign(is_churned=(df["Churn"] == "Yes"))
      .groupby("Contract")["is_churned"]
      .mean()
      .mul(100)
      .round(2)
)

# Create the bar chart
contract_churn_rate.plot(kind="bar")

plt.title("Customer Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart in the reports folder
Path("reports").mkdir(parents=True, exist_ok=True)

plt.savefig(
    "reports/churn_by_contract.png",
    dpi=300
)

plt.show()
plt.close()


df.to_csv(
    "Data/Processed/Telco-Customer-Churn-cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")