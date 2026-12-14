import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# lodaing cleaned dataset
df= pd.read_csv("cleaned_ecommerce_dataset.csv")

# =======CREATE OUTPUT OF FINAL PROJECT FOLDER======

os.makedirs("Final_Project_Output",exist_ok=True)
print("Final PROJECT START")

# ===FINAL DATA QUALITY REPORT===


quality_report=pd.DataFrame({'Column':df.columns,
                             'Data_Type':df.dtypes.astype(str).values,
                             'Missing_Values': df.isnull().sum().values,
                             'Missing_Percentage':(df.isnull().mean().values*100).round(2),
                             'Unique_Values': df.nunique().values})


quality_report.to_csv("Final_Project_Output/final_qualit_report.csv",index=False)
print("\nFINAL DATA QUALITY REPOT")
print(quality_report)

# ===SAVE CLEANED DATASET====

df.to_csv("Final_Project_Output/cleaned_eccommerce_dataset.csv",index=False)
print("\nCleaned Dataset Saved Successfully!")


# =======FINAL EDA CHART======

# Numeric Columns

numeric_columns=df.select_dtypes(include=np.number).columns

for col in numeric_columns:
    plt. figure(figsize=(8,5))
    df[col].dropna().hist(bins=30)
    plt.title(f"Distribution of{col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"Final_Project_Output/{col}_destribution.png")

    plt.close()

# =======CATEGORICAL ANALYSIS======

categorical_columns=df.select_dtypes(include=['object','category','string']).columns
for col in categorical_columns:
     if df[col].nunique()<=20:plt.figure(figsize=(9,5))
df[col].value_counts().head(10).plot(kind='bar')
plt.title(f"{col}Analysis")
plt.xlabel(col)
plt.ylabel("Count")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"Final_Project_Output/{col}_analysis.png")
plt.close()

# ==BUSINESS INSIGHTS====

insights=[]
insights.append("ECOMMERCE BUSINESS INSIGHTS")
insights.append("="*40)
insights.append(f"Total Records:{len(df)}")
insights.append(f"Total Columns:{len(df.columns)}")
insights.append(f"Duplicate Record:{df.duplicated().sum()}")
insights.append(f"Total Missing Values:{df.isnull().sum().sum()}")

#Numeric Insisghts


for col in numeric_columns:insights.append(f"\n{col}Analysis") 
insights.append(f"Average:{df[col].mean():2f}")
insights.append(f"Minimum:{df[col].min()}")
insights.append(f"Maximum:{df[col].max()}")


# Categorical Insights
for col in categorical_columns:
    if df[col].nunique()>0:
        insights.append(f"\n{col}Analysis")
        insights.append(f"Most Common:{df[col].mode().iloc[0]}")

# Save Busisness Insights
with open("Final_Project_Output/busisness_insights.text","w")as file:
    file.write("\n".join(insights))
print("\nBUSISNESS INSIGHTS GNERATED")


# ====PROFESSIONAL PROJECT REPORT=======

report = f"""
# E-COMMERCE DATA CLEANING AND ANALYSIS

# # Project overview 

This project focuses on cleaning, 
analyzing and exploring an E-commerce dataset.

# #Dataset Information

Total Rows:{df.shape[0]}
Total ColumnsL{df.shape[1]}

# #Data Quality
Total Missing Values:
{df.isnull().sum().sum()}

Total Duplicated Records:
{df.duplicated().sum()}

# # Tools Used
-Pyhton
-Pandas
-Numpy
-Matplotlib
-VS Code

# Python Activities

1.Data loading
2.Data inspection
3.Data cleaning
4.Missing Value Analysis
5.Duplicate Detection
6.Outlier Analysis
7.Exploratory Data Analysis
8.Product Analysis
9.Delivery Analysis
10.Business Insights

# # Final Output
Cleaned Dataset Data Quality Report EDA Charts Business insights

# # conclusion
The project demonstrate practical data cleaning and 
exploratory data analysis skill using python."""

with open("Final_Project_Output/Project_Report.md","w")as file:
    file.write(report)

    
print("\nPROJECT REPORT GENERATED")
print("/n~~~~~ALL TASK COMPLETED SUCCESSFULLY!!~~~~~~~")
































