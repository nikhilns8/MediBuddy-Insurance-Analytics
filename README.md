# MediBuddy Insurance Analytics & Machine Learning Capstone Project

## Project Overview

This project focuses on analyzing insurance data for MediBuddy to understand the factors influencing insurance charges and develop a machine learning model to predict insurance expenses.

The project uses data analytics, Microsoft Excel, Python, and machine learning techniques to generate meaningful business insights and recommendations.

## Business Objectives

The main objectives of this project are:

1. Analyze whether gender influences insurance charges.
2. Calculate the average insurance charges per policy.
3. Understand the impact of geographic location on insurance costs.
4. Analyze the relationship between the number of dependents and insurance charges.
5. Study the relationship between BMI and insurance expenses.
6. Evaluate the impact of smoking status on insurance charges.
7. Understand how age influences insurance costs.
8. Evaluate whether BMI-based wellness discounts should be considered.
9. Develop a machine learning model to predict insurance charges.
10. Validate and tune the model to improve prediction performance.

## Dataset Description

The project uses two primary datasets:

### 1. Personal Details Dataset
Contains the following information:
- Policy Number
- Number of Children
- Smoking Status
- Region

### 2. Insurance Price Dataset
Contains:
- Policy Number
- Age
- Gender
- BMI (Body Mass Index)
- Insurance Charges (INR)

### Data Preparation
- Both datasets contain 1,338 records.
- Policy Number was used as the common unique identifier.
- An inner join was performed to combine the datasets.
- Duplicate policy numbers and missing values were checked.
- The final merged dataset contains 1,338 records.

## Tools and Technologies Used

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data analysis, formulas and dashboard |
| Python | Data processing and machine learning |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib / Seaborn | Data visualization |
| Scikit-learn | Machine learning and model evaluation |
| GitHub | Project documentation and version control |

## Exploratory Data Analysis and Key Findings

### 1. Average Insurance Charges
The average insurance charge is approximately **₹13,270.42**.

### 2. Smoking Status
- Average charges for smokers: ₹32,050.23
- Average charges for non-smokers: ₹8,434.27

Smoking status shows a substantial association with insurance charges.

### 3. Gender
- Male average charges: ₹13,956.75
- Female average charges: ₹12,569.58

The observed difference does not establish gender as a justified policy eligibility constraint.

### 4. Geographic Region
Regional average charges:
- Northeast: ₹13,406.38
- Northwest: ₹12,417.58
- Southeast: ₹14,735.41
- Southwest: ₹12,346.94

Regional differences should be investigated further before introducing separate insurance products.

### 5. BMI
BMI has a weak positive correlation with insurance charges of approximately 0.198.

### 6. Age
Insurance charges generally increase across the age groups in the dataset.

### 7. Dependents
The relationship between the number of children and insurance charges is not consistently increasing.

## Machine Learning Model

### Algorithm Used
Random Forest Regressor

### Model Development Process

1. Load the datasets using Pandas.
2. Merge the datasets using Policy Number.
3. Separate independent variables and the target variable.
4. Encode categorical variables.
5. Scale numerical variables.
6. Split the dataset into training and testing sets.
7. Train the Random Forest Regression model.
8. Perform hyperparameter tuning using GridSearchCV.
9. Apply 5-fold cross-validation.
10. Evaluate the model using MAE, RMSE and R².

### Model Performance

| Evaluation Metric | Result |
|---|---:|
| Cross-validation MAE | ₹2,597.73 |
| Test MAE | ₹2,406.82 |
| Test RMSE | ₹4,343.77 |
| Test R² Score | 0.8785 |

The model explains approximately 87.85% of the variation in insurance charges on the held-out test dataset.

These results represent a baseline model and require further validation before production use.

## Business Recommendations

1. Do not use gender as an automatic policy eligibility restriction.
2. Monitor smoking-related risk patterns and introduce appropriate wellness initiatives.
3. Investigate regional differences in healthcare utilization and provider costs.
4. Consider age and other risk factors through appropriate actuarial analysis.
5. Do not introduce BMI-only discounts without further clinical, financial and fairness validation.
6. Use machine learning predictions as decision-support information rather than automatic policy decisions.
7. Improve future models by incorporating actual claim history, hospital expenses and policy coverage details.

## Project Files

| File Name | Description |
|---|---|
| MediBuddy_Capstone_Project_Report.pdf | Complete project report |
| MediBuddy_Insurance_Analytics.xlsx |
| MediBuddy_Model_Code.py | Python machine learning implementation |
| README.md | Project documentation |

## How to Run the Python Model

### Step 1: Install Required Libraries

```bash
pip install pandas numpy scikit-learn openpyxl
```

### Step 2: Keep the Input Datasets Available

The Python script requires the following original Excel files:

- Medibuddy insurance data personal details (1) (2).xlsx
- Medibuddy Insurance Data Price (1) (2).xlsx

Keep the authorized input files in the same directory as the Python script, or update the file paths in the code.

### Step 3: Run the Python Script

```bash
python MediBuddy_Model_Code.py
```

### Step 4: Review the Output

The script displays:
- Best hyperparameters
- Cross-validation MAE
- Test MAE
- Test RMSE
- Test R² Score

## Conclusion

This project demonstrates how data analytics and machine learning can support insurance cost analysis and business decision-making.

The analysis identifies smoking status and age as important factors associated with insurance charges. The Random Forest Regression model provides a promising starting point for predicting insurance expenses.

Further validation, additional claim data and responsible model governance would be necessary before applying the model to real insurance pricing decisions.

---

**Project:** MediBuddy Insurance Analytics & Machine Learning

**Project Type:** Data Analytics and Machine Learning Capstone

**Tools:** Excel | Python | Pandas | Scikit-learn | GitHub
