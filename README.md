# Telecom Customer Churn Analytics & Prediction

An end-to-end Data Analytics and Machine Learning project to analyze customer churn, identify high-risk customers, and predict customer churn using historical telecom customer data.

## 1. Problem Statement

Telecom companies face customer churn when customers discontinue their services or switch to competitors.

High customer churn leads to revenue loss and affects business growth.

This project analyzes customer data to identify churn patterns, understand customer behavior, predict customers who are likely to leave, and help telecom companies take preventive actions.

## 2. Project Objectives

- Analyze telecom customer data to understand customer behavior.
- Identify important factors influencing customer churn.
- Perform data cleaning and exploratory data analysis (EDA).
- Build and evaluate machine learning classification models.
- Predict customers who are likely to churn.
- Categorize customers into Low, Medium, and High risk groups.
- Develop interactive Power BI dashboards.
- Provide business insights to support customer retention strategies.

## 3. Technologies Used

### Programming & Data Analysis

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

### Database & Cloud

- SQL
- Snowflake
- Azure Databricks

### Machine Learning

- Scikit-learn
- Decision Tree
- Random Forest
- Gradient Boosting
- XGBoost

### Business Intelligence

- Microsoft Power BI
- DAX

### Development Tools

- Google Colab
- Visual Studio Code
- Git & GitHub

## 4. Dataset Description

The project uses the Telco Customer Churn dataset.

- Total Records: 7,043 customers
- Total Columns: 23
- Target Variable: Churn
- Customer Identifier: customerID

### Important Features

- Gender
- SeniorCitizen
- Partner
- Dependents
- Tenure
- InternetService
- Contract
- MonthlyCharges
- TotalCharges
- PaymentMethod
- Churn

### Data Preprocessing

- Handled missing values in TotalCharges.
- Replaced 11 missing TotalCharges values with 0.
- Checked and verified duplicate records.
- Prepared the cleaned dataset for analysis and machine learning.

## 5. Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. SQL Business Analysis
5. Snowflake Data Warehousing
6. Azure Databricks Data Processing
7. Machine Learning Model Development
8. Model Evaluation and Comparison
9. Customer Churn Prediction
10. Customer Risk Categorization
11. Power BI Dashboard Development
12. Business Insights and Recommendations

## 6. Machine Learning Models

The project uses multiple machine learning classification algorithms to predict customer churn.

### Algorithms Implemented

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- Gradient Boosting Classifier
- XGBoost Classifier

### Model Evaluation Techniques

- Train-Test Split
- Confusion Matrix
- Accuracy
- Precision
- Recall
- F1-Score
- Cross-Validation
- Hyperparameter Tuning

### Prediction Output

The selected model predicts whether a customer is likely to churn or stay.

Customers are also categorized into three risk levels:

- High Risk
- Medium Risk
- Low Risk

## 7. Power BI Dashboards

The project includes four interactive Power BI dashboards.

### Dashboard 1: Executive Overview

Provides an overall summary of customer data, churn rate, and business performance.

### Dashboard 2: Customer Churn Analysis

Analyzes churn patterns based on customer demographics, services, and contract types.

### Dashboard 3: Revenue & Customer Segmentation

Analyzes customer revenue, monthly charges, and customer segments.

### Dashboard 4: ML Churn Risk Intelligence

Displays machine learning predictions, churn probabilities, and customer risk categories.

These dashboards help businesses understand customer behavior and make data-driven decisions.

## 8. Key Business Insights

The project helps identify important customer churn patterns.

- Month-to-month contract customers show a higher churn rate.
- Customers with longer contract periods show lower churn rates.
- Customer tenure is an important factor in understanding churn behavior.
- Machine learning predictions help identify customers with a higher risk of leaving.
- Risk categorization helps businesses prioritize customer retention activities.

### Business Recommendations

- Provide special retention offers to high-risk customers.
- Encourage customers to choose long-term contracts.
- Improve customer support and service quality.
- Monitor customer churn risk regularly.
- Use data-driven strategies to improve customer retention.

## 9. Project Architecture

The project follows an end-to-end data analytics and machine learning workflow.

1. **Data Source:** Telco Customer Churn Dataset
2. **Data Processing:** Python, Pandas and Azure Databricks
3. **Data Warehousing:** Snowflake
4. **Data Analysis:** Python and SQL
5. **Machine Learning:** Scikit-learn and XGBoost
6. **Prediction:** Customer churn probability and risk classification
7. **Visualization:** Microsoft Power BI
8. **Output:** Business insights and customer retention recommendations

## 10. Project Results

- Successfully processed 7,043 telecom customer records.
- Completed data cleaning and exploratory data analysis.
- Performed SQL business analysis.
- Implemented Snowflake data warehousing.
- Explored data processing using Azure Databricks.
- Built and compared multiple machine learning classification models.
- Generated churn predictions for 1,409 test customers.
- Categorized predicted customers into Low, Medium, and High risk groups.
- Developed four interactive Power BI dashboards.

### Customer Risk Distribution

| Risk Category | Customer Count |
| ------------- | -------------: |
| Low Risk      |            998 |
| Medium Risk   |            292 |
| High Risk     |            119 |
| **Total**     |      **1,409** |

## 11. Future Enhancements

- Deploy the machine learning model using FastAPI.
- Build a REST API for real-time customer churn prediction.
- Containerize the application using Docker.
- Deploy the application on Google Cloud Platform (GCP).
- Automate data pipelines and model monitoring.
- Improve model performance with advanced machine learning techniques.
- Develop an AI-powered customer retention recommendation system.

## 12. Project Structure

The complete project folder structure will be updated after integrating all project files, including Power BI dashboards and Azure Databricks notebooks.



## Live Deployment

The Telecom Customer Churn Prediction API is deployed on Render Cloud.

- **Live API:** https://telecom-customer-churn-analytics-uxhi.onrender.com
- **API Documentation:** https://telecom-customer-churn-analytics-uxhi.onrender.com/docs
- **Health Check:** https://telecom-customer-churn-analytics-uxhi.onrender.com/health

### Deployment Features
- Cloud-hosted FastAPI application
- Machine Learning model loaded successfully
- Real-time customer churn prediction
- Churn probability and risk category
- REST API testing through Swagger UI
