# Databricks notebook source

df = spark.table("learn_get_started_de_stephenraj14092005.default.telco_customer_churn_cleaned")

display(df)


# COMMAND ----------

df.printSchema()

# COMMAND ----------


from pyspark.sql.functions import col, sum

# Count null values in every column
null_counts = df.select([
    sum(col(c).isNull().cast("int")).alias(c)
    for c in df.columns
])

# Display null value results
display(null_counts)


# COMMAND ----------

df = spark.table(
    "learn_get_started_de_stephenraj14092005.default.telco_customer_churn_cleaned"
)

display(df)

# COMMAND ----------

# DBTITLE 1,Churn Overview
from pyspark.sql.functions import col, count, round, avg, when

# Overall churn overview
df_overview = df.agg(
    count("*").alias("total_customers"),
    count(when(col("Churn") == "Yes", 1)).alias("churned_customers"),
    round(count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1).alias("churn_rate_pct"),
    round(avg("MonthlyCharges"), 2).alias("avg_monthly_charges"),
    round(avg("TotalCharges"), 2).alias("avg_total_charges"),
)

display(df_overview)

# COMMAND ----------

# DBTITLE 1,Churn by Contract
# Churn rate and customer count by contract type
contract_churn = (df.groupBy("Contract")
    .agg(
        count("*").alias("customers"),
        round(count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1).alias("churn_rate_pct"),
    )
    .orderBy("churn_rate_pct", ascending=False)
)

display(contract_churn)

# COMMAND ----------

# DBTITLE 1,Churn by Tenure Group
# Churn rate by tenure group
tenure_churn = (df.groupBy("TenureGroup")
    .agg(
        count("*").alias("customers"),
        round(count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1).alias("churn_rate_pct"),
    )
)

display(tenure_churn)

# COMMAND ----------

# DBTITLE 1,Churn by Payment Method and Charges
# Churn rate by payment method and average monthly charges by churn status
payment_churn = (df.groupBy("PaymentMethod")
    .agg(
        count("*").alias("customers"),
        round(count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1).alias("churn_rate_pct"),
    )
    .orderBy("churn_rate_pct", ascending=False)
)

charges_by_churn = (df.groupBy("Churn")
    .agg(
        count("*").alias("customers"),
        round(avg("MonthlyCharges"), 2).alias("avg_monthly_charges"),
    )
)

display(payment_churn)
display(charges_by_churn)

# COMMAND ----------

df = spark.table(
    "learn_get_started_de_stephenraj14092005.default.telco_customer_churn_cleaned"
)

display(df)

# COMMAND ----------

from pyspark.sql.functions import col, count, round, avg, when

# COMMAND ----------


# 1. Overall Churn Overview
df_overview = df.agg(
    count("*").alias("total_customers"),
    count(when(col("Churn") == "Yes", 1)).alias("churned_customers"),
    round(
        count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1
    ).alias("churn_rate_pct"),
    round(avg("MonthlyCharges"), 2).alias("avg_monthly_charges"),
    round(avg("TotalCharges"), 2).alias("avg_total_charges")
)

# 2. Contract-wise Churn
contract_churn = (
    df.groupBy("Contract")
    .agg(
        count("*").alias("customers"),
        round(
            count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1
        ).alias("churn_rate_pct")
    )
    .orderBy("churn_rate_pct", ascending=False)
)

# 3. Tenure-wise Churn
tenure_churn = (
    df.groupBy("TenureGroup")
    .agg(
        count("*").alias("customers"),
        round(
            count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1
        ).alias("churn_rate_pct")
    )
)

# 4. Payment Method Analysis
payment_churn = (
    df.groupBy("PaymentMethod")
    .agg(
        count("*").alias("customers"),
        round(
            count(when(col("Churn") == "Yes", 1)) / count("*") * 100, 1
        ).alias("churn_rate_pct")
    )
    .orderBy("churn_rate_pct", ascending=False)
)

# 5. Charges Analysis
charges_by_churn = (
    df.groupBy("Churn")
    .agg(
        count("*").alias("customers"),
        round(avg("MonthlyCharges"), 2).alias("avg_monthly_charges")
    )
)

print("All 5 Analysis DataFrames Created Successfully!")


# COMMAND ----------

display(df_overview)
display(contract_churn)
display(tenure_churn)
display(payment_churn)
display(charges_by_churn)


# COMMAND ----------

catalog = "learn_get_started_de_stephenraj14092005"
schema = "default"

# Save Overall Churn
df_overview.write.mode("overwrite").saveAsTable(
    f"{catalog}.{schema}.churn_overview"
)

# Save Contract Analysis
contract_churn.write.mode("overwrite").saveAsTable(
    f"{catalog}.{schema}.contract_churn"
)

# Save Tenure Analysis
tenure_churn.write.mode("overwrite").saveAsTable(
    f"{catalog}.{schema}.tenure_churn"
)

# Save Payment Analysis
payment_churn.write.mode("overwrite").saveAsTable(
    f"{catalog}.{schema}.payment_churn"
)

# Save Charges Analysis
charges_by_churn.write.mode("overwrite").saveAsTable(
    f"{catalog}.{schema}.charges_by_churn"
)

print("All 5 Analysis Tables Saved Successfully!")

# COMMAND ----------

spark.sql("SHOW TABLES IN learn_get_started_de_stephenraj14092005.default").show()