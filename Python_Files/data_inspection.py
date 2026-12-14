from operator import index

import pandas as pd 
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

project_path=Path(__file__).resolve().parent.parent

file_path=project_path/"Data"/"E-commerce_dataset_Kaggle.csv"

df=pd.read_csv(file_path)

print("Originaal Dataset Loded Successfully!")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nRows nd columns:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

# Missing Values analysis
print("\nMissing Values Analysis:")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0])

# Missing Percentage
missing_percentage = ( df.isnull().sum()/ len(df)) *100
print(missing_percentage)

# Data type analysis
print("\nData Type Analysis:")
print(df.dtypes)

# Numerical Values Analysis
print("\nNumeriacal Values of columns Analyssis:")
print(df.describe().T)

# Data Quality Report 
quality_report=pd.DataFrame({"Missing_values":df.isnull().sum(),
                             "Missing_percentage":(missing_values / len(df)) *100,
                             "Data Type":df.dtypes})

quality_report.to_csv("data_quality_report.csv") #save report

print("\nData Quality Report Saved as 'data_quality_report.csv' in the curent directory.")

# Check duplicate vallue in individual columns
print("/n--column-wise Duplcate Analysis--")

for col in df. columns:
    duplicate_count= df[col].duplicated().sum()

    print(col,":",duplicate_count)
    print(df.columns.tolist())


#Missing Values Investigation report

print("\n--MISSING VALUS REPORT--")

missing_report=pd.DataFrame({"Missing_values":df.isnull().sum(),
                             "Missing_percentage":(missing_values / len(df)) *100})

print(missing_report)

missing_report.to_csv("missing_report.to_csv") #save report
print("/nMissing Values Report Saved!")

# Unique value analysis
print("\n--UNIQUE VALUE ANALYSIS--")
for col in df.columns:
    unique_count = df[col].nunique()
    print(col,":",unique_count)

    sample_value = df[col].dropna().unique()[:10]
    print(col,":",sample_value)

# Numerical Data Investigation
print("\n--NUMERICAL DATA ANALYSIS--")

numerical_columns=df.select_dtypes(include=['int64','float64']).columns
for col in numerical_columns:
    print("\nColumn:",col)
    print("Minimum:",df[col].min())
    print("Maximum:",df[col].max())
    print("Mean:",df[col].mean())

# Create a seprate working copy of the dataset for future analysis

cleaned_df=df.copy()
print("Working copy created successfully!")

# Gender Standardization

cleaned_df['Gender']=(cleaned_df['Gender']
    .astype('string')
    .str.strip()
    .str.lower()
    .str.replace(r'[^a-z]',"",regex=True)
)

# spelling variations
gender_mapping={
    'female':"Female",
    'femal':"Female",
    'male':'Male'
}

cleaned_df['Gender']=cleaned_df['Gender'].replace(gender_mapping)

# convert empty string into missing value

cleaned_df['Gender']=cleaned_df['Gender'].replace('',pd.NA)

# Result
print("\n---FINAL GENDER CLEANING---")

print(cleaned_df['Gender'].value_counts(dropna=False))

print("\nUnique Gender Values:")
print(cleaned_df['Gender'].unique())


# Product subcategory
print("\n--PRODUCT SUBCATEGORY ANALYSIS--")
print(cleaned_df['Product_subCategory'].value_counts())

print("\nUnique Categories:")
print(cleaned_df['Product_subCategory'].unique())

# Standardize Product categories
cleaned_df["Product_subCategory"]=(cleaned_df["Product_subCategory"]
                                   .astype('string')
                                   .str.replace(r'[^A-Za-z0-9\s]',"",regex=True)
                                   .str.strip()
                                   .str.replace(r'\s+',"",regex=True)
                                   .str.title()
                                   )


# stanardize similar category
category_mapping= {'Watches':'Watch',
            'Tv':'TV'
 }

cleaned_df["Product_subCategory"]=(cleaned_df["Product_subCategory"]
                                   .replace(category_mapping))


print("n--Final Product Subcategory cleaning--")
print("Unique Categories:")
print(cleaned_df["Product_subCategory"].nunique())
print(cleaned_df["Product_subCategory"].value_counts())
print("\nRemaining special characters in Product_subCategory:")
print(cleaned_df[cleaned_df["Product_subCategory"].str.contains(r'[^A-Za-z0-9]',na=False)
      ]['Product_subCategory'].unique())


# NUMERIC DATA CLEANING
print("\n---NUMERIC DATA CLEANING---")

numeric_columns=[
    'Age',
    'Totalhours_spendonApp', 
    'Numberof_ timesOrdered', 
    'NumberofTimes_ordersAccepted',
    'Number_ofTimes_ordersDeclined',
    'Product_realprice', 
    'Product_marketingPrice',
    'Quantity',
    'Discount',
    'DeliveryCharge',
    'Sales',
    'Cost', 
    'Revenue',
    'Profit'
]
print("\nBefore Conversion:")
print(cleaned_df[numeric_columns].dtypes)

# convert column into numeric type
for col in numeric_columns:
    cleaned_df[col]=pd.to_numeric(cleaned_df[col],errors='coerce')
    
print("\nAfter conversion:")
print(cleaned_df[numeric_columns].dtypes)


# Invalid value analysis
print("\n---INVALID NUMERIC VALUE ANALYSIS---")
print(cleaned_df[numeric_columns].isnull().sum())

# statastically channges in numeric value
print("\n--STATASTICAL ANALYSIS OF NUMERIC COLUMNS--")

print(cleaned_df[numeric_columns].describe())

# Missing value after numeric conversion
print("\n---MIISING VALUE ANALYSIS AFTER NUMERIC CONVERSION---")

print(cleaned_df[numeric_columns].isnull().sum())

# negetive value anaysis
print("\n--NEGETIVE VALUE ANALYSIS--")

for col  in numeric_columns:
    negetive_count=(cleaned_df[col]<0).sum()

    if negetive_count>0:
        print(col,":",negetive_count)

# OUTELIER DETECTION USING IQR
print("\n---OUTLIER DETECTION---")

for col in numeric_columns:
    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)

    IQR = Q3-Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = cleaned_df[(cleaned_df[col]<lower_limit) | (cleaned_df[col]>upper_limit)]

    print("\n--Column--:",col)
    print("Lower Limit:",lower_limit)
    print("Upper Limit:",upper_limit)
    print("Oulier Count:",len(outliers))

# Inspect Sales Outliers

    col = 'Sales'
    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)

    IQR = Q3-Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    sales_outliers = cleaned_df[(cleaned_df[col]<lower_limit) | (cleaned_df[col]>upper_limit)]

    print("\n---SALES OUTLIER DETAILS---")
    print(sales_outliers[[col]].head(20))
    print("\nTotal Sales Outliers:",len(sales_outliers))

    # OUTLIER SUMMARY REPORT

    outlier_report_df = []
    for col in numerical_columns:

        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)
        
        IQR = Q3-Q1
        
        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        count = ((cleaned_df[col]<lower_limit) | (cleaned_df[col]>upper_limit)).sum()

        percentage = (count/len(cleaned_df))*100

        outlier_report_df.append({
            'Column': col,
            'Lower_Limit': lower_limit,
            'Upper_limit':upper_limit,
            'Outlier_Count': count,
            'Outlier_Percentage':round(percentage,2)
        })

        outlier_df = pd.DataFrame(outlier_report_df)
        
        print(outlier_df)
        
        outlier_df.to_csv(
            'outlier_analysis_report.csv',
            index=False
            )

        print("Outlier Report Saved Successfully!")

    # Outlier Inspection
    for col in numerical_columns:
    
        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)
            
        IQR = Q3-Q1
            
        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        outliers=cleaned_df[(cleaned_df[col]<lower_limit) | (cleaned_df[col]>upper_limit)]

        print(f"\nColumn:{col}")
        print("Outlier Count:",len(outliers))
        print("Outlier Values:")
        print(outliers[col].head(10))

        cleaned_df.to_csv("cleaned_ecommerce_dataset.csv",index=False)
        print("Cleaned Dataset Saved Successfully!")

    # combined Outlier Analysis
    import pandas as pd

    numeric_cols = cleaned_df.select_dtypes(include='number').columns
    outlier_results = []

    for col in numeric_cols:
        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)

        IQR = Q3 - Q1

    lower_limit = Q1-1.5 * IQR
    upper_limit = Q3+1.5 * IQR

    outliers =[(cleaned_df[col]<lower_limit) | (cleaned_df[col]>upper_limit)]

    count = len(outliers)
    percentage = (count/len(cleaned_df))*100

    outlier_results.append({
        'Column':col,
        'Lower_Limit':lower_limit,
        'Upper_Limit':upper_limit,
        'Outlier_Count':count,
        'Outlier_Percentage':percentage
    })

#  Create Final Report

    outlier_report_df = pd.DataFrame(outlier_results)
    print("\n--COMBINED OUTLIER ANALYSIS--")

    print(outlier_report_df.to_string(index=False))
    
    # save Report
    outlier_report_df.to_csv("final_outlier_report_df.csv",index=False)
    print("\nOutlier Report Saved Successfully!s")


#============EXPLORATORY DATA ANALYSIS(EDA)==============#

print("\n---EDA ANALYSIS---")
# DATASET INFORMATION
print("\nDataset Shape:",cleaned_df.shape)

# STATISTICAL SUMMARY
print("\nStatistical Summary:")
print(cleaned_df.describe())

# CORRELATION ANALYSIS
print("/nCorrelation Analysis:")
print(cleaned_df.select_dtypes(include='number').corr())
#  DATA DISTRIBUTION 
# Numerical columns distribution analysis
print("\n---DATA DISTRIBUTION ANALYSIS---")
cleaned_df.hist(figsize=(15,12))
plt.tight_layout()
plt.savefig("data_distribution.png")
plt.show()

# Correlation Heatmap

plt.figure(figsize=(12,8))
sns.heatmap(cleaned_df.select_dtypes(include='number').corr(),annot=True,cmap='coolworm')
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

# Sale vs Profit

plt.figure(figsize=(10,6))

plt.scatter(cleaned_df['Sales'],cleaned_df['Profit'])
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.title("Sales vs Profit")
plt.savefig("sales_vs_profit.png")
plt.show()

#  Sale Distribution 
plt.figure(figsize=(10,5))

sns.histplot(data=cleaned_df,x='Sales',bins=30,kde=True)
plt.title('Sale Distribution Analysis')
plt.xlabel('Sales')
plt.ylabel('Frequency')
plt.show()


































