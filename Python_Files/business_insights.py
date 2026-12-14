import pandas as pd
import matplotlib.pyplot as plt



df=pd.read_csv("cleaned_ecommerce_dataset.csv")

print("Dataset Columns:")
print(df.columns.tolist())

print("\nDataset Overview:")
print(df.head())

print("\nStatistical Summary:")
print(df.describe())

# SALES ANALYSIS
print("\n---Sales Analysis---")

total_sales = df['Sales'].sum()

average_sales = df['Sales'].mean()

highest_sales = df['Sales'].max()

lowest_sales = df['Sales'].min()

print("Total Sales:",total_sales)
print("Average Sales:",average_sales)
print("Highest Sales:",highest_sales)
print("Lowest Sales:",lowest_sales)

# PROFIT ANALYSIS

print("\n---Profit Analysis---")

total_profit = df['Profit'].sum()

average_profit = df["Profit"].mean()

highest_profit = df["Profit"].max()

lowest_profit = df["Profit"].min()

loss_orders = (df["Profit"]<0).sum()

print("Total Profit:",total_profit)
print("Average Profit:",average_profit)
print("Highest Profit:",highest_profit)
print("Lowest Profit:",lowest_profit)
print("number of loss orders:",loss_orders)


print("\n--Product Related Columns---")

print([col for col in df.columns if 'product' in col.lower() or 'category' in col.lower()])



# PRODUCT CATEGEORY ANALYSIS

print("\n---Product subCategory Analysis---")

category_sales_analysis = df.groupby('Product_subCategory').agg(
                            Total_Sales=('Sales','sum'),
                            Total_Profit=('Profit','sum'))

category_sales_analysis['Total_Orders']=df.groupby('Product_subCategory').size()
print(category_sales_analysis)

print("\n---Highest sales Category---")
print(category_sales_analysis['Total_Sales'].idxmax())

print("\n---Highest Profit Category---")
print(category_sales_analysis['Total_Profit'].idxmax())

# save Report to csv
category_sales_analysis.to_csv("product_subcategory_analysis_report.csv")
print("\nProduct subCategory Report Saved Successfully!")

# CUSTOMER GENDER ANALYSIS

print("\ n---Customer Gender Analysis---")
gender_analysis = df.groupby('Gender').agg(
    Total_Sales=('Sales','sum'),
    Total_Profit=('Profit','sum')
)
gender_analysis['Total_Orders'] = df.groupby('Gender').size()

print(gender_analysis)

# Highest sales gender
print("\nHighest Sales Gender:")
print(gender_analysis["Total_Sales"].idxmax())

# Save Report to csv
gender_analysis.to_csv('gender_analysis-report.csv')
print("\nGender Analysis report Saved Successfully!")

# check payment -related columns
payment_cols = [col for col in df.columns if 'payment' in col.lower() 
                or 'mode' in col.lower()]

print("Payment  Columns:",payment_cols)

# check unique payment modes
print(df['PaymentMode'].value_counts(dropna=False))

# Data chaecking for payment mode
print("\n---Payment Mode Analysis---")
print("\n BEFORE CLEANING")

print("\nMissing Values:")
print(df['PaymentMode'].isnull().sum())

print("\nUnique Payment Modes:")
print(df['PaymentMode'].value_counts(dropna=False))


print("Duplicate Columns:",df.columns[df.columns.duplicated()].tolist())


# Remove special charecter
df['PaymentMode'] = (df['PaymentMode'].str.replace(r'[^a-zA-Z0-9\s]','',regex=True)
.str.strip().str.title())

df['PaymentMode'] = (df['PaymentMode'].astype('string')
                     .str.replace(r'\s+','',regex=True).str.strip())

# Standerdize Payment Modes 
payment_mapping ={
    'Cc':'Credit Card','CreditCard':'Credit Card',
    'Debit Card': 'Debit Card',
    'Net Banking': 'Net Banking',
    'CashOnDelivery': 'Cash On Delivery',
    'Cod': 'Cash On Delivery',
    'Wallet Payment': 'Wallet',
    'Wallet':'Wallet',
    'WalletsPayment': 'Wallet',
    'WalletPayment': 'Wallet',
    'Paytm':'Paytm',
    'Phonepe': 'PhonePe',
    'Emi': 'EMI',
    'Upi': 'UPI'
    }
df['PaymentMode'] = df['PaymentMode'].replace(payment_mapping)

# check final categories
print("\nFinal Payment Modes:")
print(df['PaymentMode'].value_counts(dropna=False))



# Data Cleaning
df['PaymentMode'] = (df['PaymentMode'].astype("string")
                   .str.strip()
                   .str.title()
                   )

df['PaymentMode'] = df['PaymentMode'].replace("",pd.NA)

print("\n---AFTER CLEANING---")
print("\nMissing Values:")
print(df['PaymentMode'].isnull().sum())

# Handle missing values
df['PaymentMode'] = df['PaymentMode'].fillna('Unknown')
print("\nAfter Handling Missing Value:")
print(df['PaymentMode'].value_counts())


# Payment mode wise count
print("\nPayment Mode Wise Count:")
print(df["PaymentMode"].value_counts(dropna=False))


# Payment percentage analysis
print("\n---Payment Percentage analysis---")
payment_percentage = (df['PaymentMode'].value_counts(normalize=True, dropna=True)*100)
print("\n---PAYMENT MODE WISE PERCENTAGE---")
print(payment_percentage.round(2))



# 1.BAR CHART (importing matplotlib.pyplot as plt)

payment_count = df['PaymentMode'].value_counts()
plt.figure(figsize=(10,5))
payment_count.plot(kind='bar')

plt.title('Payment Mode Distribution')
plt.xlabel('Payment Mode')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)

# plt.tight_layout()
plt.show()


# Pie Chart

payment_count = df['PaymentMode'].value_counts()
plt.figure(figsize=(8,8))
plt.pie(payment_count,labels=payment_count.index,autopct='%1.1f%%',
        startangle=90)

plt.title('Payment Mode percentage Distribution')
plt.show()


# save payment mod analysis report to csv
payment_analysis_report = df['PaymentMode'].value_counts().reset_index()
payment_analysis_report.columns = ['PaymentMode','Count']

payment_analysis_report['Percentage'] = (payment_analysis_report['Count']/
                                         payment_analysis_report['Count'].sum()*100).round(2)

payment_analysis_report.to_csv(
    'payment_mode_analysis_report,csv',index=False)

print("Payment Mode Report Saved Successfully!")
print(payment_analysis_report)


# Check delivery related columns
delivery_cols = [col for col in df.columns if 'delivery'in col.lower()
                 or 'status' in col.lower()
                 or 'ship'in col.lower()]

print('Delivery Related Columns:',delivery_cols)

# Delivery Data Checking and cleaning
delivery_columns=['ShippingDate',
                  'DeliveryCharge',
                  'DeliveryStatus',
                  'DeliveryRegion',
                  'DeliveryState']

# Data  checking
print("DELIVERY DATA CHECKING")
print("\nMissing Values:")
print(df[delivery_columns].isnull().sum())
print("\nUnique Values:")

for col in delivery_columns:
    print(f"\n{col}:")
    print(df[col].nunique())

# Data cleaning (Remove extra spaces)

text_columns = ['DeliveryStatus',
                'DeliveryRegion',
                'DeliveryState']

for col in text_columns: df[col]=(df[col].astype('string')
                                  .str.replace(r'\s+','',regex=True)
                                  .str.strip().str.title())

# Clean Delivery charge
df['DeliveryCharge']= pd.to_numeric(df['DeliveryCharge'],errors='coerce')

# clean Shipping Date
df['ShippingDate']= pd.to_datetime(df['ShippingDate'],errors='coerce')


# After cleaning
print("\nAfter Cleaning")
print("\nMissing Values:")
print(df[delivery_columns].isnull().sum())
print("\nCleaning Completed!")


# DELIVERY STATUS ANALYSIS

print("--Before Cleaning missing values:",df['DeliveryStatus'].isnull().sum())
print("\nDelivery Status:")
print(df['DeliveryStatus'].value_counts(dropna=False))

# Data Cleaning
df['DeliveryStatus']= (df['DeliveryStatus']
                     .astype('string')
                     .str.replace(r'[^a-zA-Z0-9]',"",regex=True)
                                  .str.replace(r'\s+','',regex=True)
                                  .str.strip()
                                  .str.title())

df['DeliveryStatus']=df['DeliveryStatus'].replace('',pd.NA)

# After cleaning
print("\n--After Cleaning missing values:",df['DeliveryStatus'].isnull().sum())

# Delivery Status Wise Count
print("\n--Delivery Status Wise Count--")

delivery_count=df['DeliveryStatus'].value_counts(dropna=False)

print(delivery_count)


# Delivery Status Percentage Analysis
delivery_percentage=(df['DeliveryStatus'].value_counts(normalize=True,dropna=True)*100)
print("\n--Delivery Status Percentage--")
print(delivery_percentage.round(2))


# Prepare Delivery Status Data delivery_count=
df['DeliveryStatus'].fillna('Unknown').value_counts()

# 1. BAR CHART
plt.figure(figsize=(10,5))
delivery_count.plot(kind='bar')
plt.title('Delivery Status Analysis')
plt.xlabel('Delivery Status')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
# plt.tight_layout()
plt.savefig('delivery_status_bar_chart.png')
plt.show()

# PIE CHART
plt.figure(figsize=(8,8))
delivery_count.plot(kind='pie',
                    autopct='%1.1f%%',
                    startangle=90)

plt.title('Delivery Status Percentage')
plt.ylabel("")
plt.tight_layout()
plt.savefig('delivery_status_pie_chart.png')
plt.show()

# Delivery Status analysis Report in to csv

delivery_report= df['DeliveryStatus'].fillna('Unknown').value_counts().reset_index()
delivery_report.columns=['DeliveryStatus','Count']
delivery_report['Percentege']=(delivery_report['Count']/
                               delivery_report['Count'].sum()*100).round(2)

# Save csv report
delivery_report.to_csv(
    'delivery_status_analysis-report.csv',index=False)
print("\nDelivery Status Analysis Report:")
print(delivery_report)
print("\nReport Saved Successfully!")

# ====DELIVERY CHARGE ANALYSIS=====
# Before cleaning
print("\nDelivery charge analysis Before cleaning")
print("Missing Values:",df['DeliveryCharge'].isnull().sum())
print("\nData Type:")
print(df['DeliveryCharge'].dtype)

print("\nUnique Values:")
print(df['DeliveryCharge'].nunique())

print("\nBasic statastics:")
print(df['DeliveryCharge'].describe())

# Data Cleaning (convert to numeric)
df['DeliveryCharge']=pd.to_numeric(df['DeliveryCharge'],errors='coerce')

# After Cleaning
print("\n--After Cleaning--")
print("Missing Values:",df['DeliveryCharge'].isnull().sum())

print("\nDataType:")
print(df['DeliveryCharge'].dtype)

print("\nCleaned Statistics:")
print(df['DeliveryCharge'].describe())

# Outlier Detection IQR Method

Q1=df['DeliveryCharge'].quantile(0.25)
Q3=df['DeliveryCharge'].quantile(0.75)

IQR=Q3-Q1

lower_limit=Q1-1.5*IQR
upper_limit=Q3+1.5*IQR

outliers=df[(df['DeliveryCharge']<lower_limit)|(df['DeliveryCharge']>upper_limit)]

print("\n--Outlier Analysis--")

print("Lower Limit:",lower_limit)
print("Upper Limit:",upper_limit)
print("Total Outliers:",len(outliers))


# DELIVERY CHARGE STATISTICS
delivery_charge_report=pd.DataFrame({'Metric':['Total Records',
                                               'Missing Values',
                                               'Mean',
                                               'Median',
                                               'Minimum',
                                               'Maximum',
                                               'Standard Deviation',
                                               'Total Outliers'],
                                               'Value':[len(df),
                                                        df['DeliveryCharge'].isnull().sum(),
                                                        df['DeliveryCharge'].mean(),
                                                        df['DeliveryCharge'].median(),
                                                        df['DeliveryCharge'].min(),
                                                        df['DeliveryCharge'].max(),
                                                        df['DeliveryCharge'].std(),
                                                        len(outliers)]})

print("\n--DELIVERY CHARGE REPORT--")
print(delivery_charge_report)

# Save Report
delivery_charge_report.to_csv('delivery_charge_analysis_report.csv',index=False)
print("\nDelivery Charge Report Saved Successfully!")

# HISTOGRAM (import matplotlib.pyplot as plt)

plt.figure(figsize=(10,5))
df['DeliveryCharge'].dropna().plot(kind='hist',bins=20)
plt.title('Delivery Charge Distribution')
plt.xlabel('Delivery Charge')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('delivery_charge_histogram.png')
plt.show()

# BOXPLOT

plt.figure(figsize=(8,5))
df.boxplot(column='DeliveryCharge')
plt.title('Delivery Charge Outlier Analysis')
plt.ylabel('Delivery Charge')

plt.tight_layout()
plt.savefig('delivery_charge_boxplot.png')
plt.show()
print("\nDelivery Charge Analysis Completed!")

# ========DELIVERY REGION ANALYSIS===========
# Before Cleaning
print("--Before Cleaning Missing Values:",df['DeliveryRegion'].isnull().sum())
print("\nRegion Wise Count:")
print(df['DeliveryRegion'].value_counts(dropna=False))

# DATA CLAEANING
df['DeliveryRegion']=(df['DeliveryRegion'].astype('string')
                      .str.replace(r'\s+','',regex=True)
                      .str.strip()
                      .str.title())

df['DeliveryRegion']=df['DeliveryRegion'].replace('',pd.NA)
print(df['DeliveryRegion'].value_counts(dropna=False))

# After Cleaning
print("\n--After Cleaning Missing Value:",df['DeliveryRegion'].isnull().sum())

# REGION WISE COUNT
region_count=df['DeliveryRegion'].value_counts(dropna=False)

print("\n--Region Wise Count---")
print(region_count)

# Region wise percentage
region_percentage=(df['DeliveryRegion'].value_counts(normalize=True)*100)
print("\n---Region Wise Percentage--")
print(region_percentage.round(2))


# final clening
df['DeliveryRegion']=(df['DeliveryRegion'].astype('string')
                      .str.replace(r'[^a-zA-Z]','',regex=True)
                      .str.strip()
                      .str.title())

print(df['DeliveryRegion'].value_counts(dropna=False))


































































