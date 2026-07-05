import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

csv_df = pd.read_csv(
    "student_registration_dataset.csv"
)

xlsx_df = pd.read_excel(
    "student_registration.xlsx"
)

#Display the first five rows of the dataset
print(csv_df.head())
print(xlsx_df.head())

#Check Rows and Columns
print(csv_df.shape)

#Check missing values
print(csv_df.isnull().sum())

#Check datatypes
csv_df.info()

#Check Columns
print(csv_df.columns)

#Summary statistics
print(csv_df.describe(include="all"))

# for col in csv_df.select_dtypes(include=["object", "string"]):
#     print("\n", col)
#     print(csv_df[col].value_counts().head(10))    
    
#Data Cleaning

csv_df = csv_df.drop_duplicates()

#Handling missing values
csv_df["email"] = (
    csv_df["email"].
    fillna("unknown@student.com"))

csv_df["registration_date"] = (
    csv_df["registration_date"].
    fillna("2026-01-01")
)

#Fix inconsistent text
csv_df["program"] = (
    csv_df["program"].
    str.strip().
    str.title()
    
)


#Transform the data: Rename columns
csv_df.rename(
    columns={"fee_status":"payment_status"
             
    },inplace=True
)

#Creat a new column
csv_df["adult"] = np.where(
    csv_df["age"] >= 18,
    "yes", "no"
)


csv_df = csv_df.sort_values(
    by= "registration_date"
)


#Clean email format
csv_df["email"] = (csv_df["email"]
                   .str.lower())


csv_df["phone_number"] = (csv_df["phone_number"]
                    .astype(str)    
                    .str.replace(
                        r"\D",
                        "",
                        regex=True    
                    ))


#Merged Dataset
merged = pd.merge(
    csv_df,
    xlsx_df[
        ["student_id",
         "registration_date"]
        ],
    on="student_id"
     
    
)

merged.drop(
    columns=["registration_date_y"],
    inplace=True
)

merged.rename(
    columns={
        "registration_date_x":
        "registration_date"
    },
    inplace=True
)

print("Merged columns")
print(merged.columns)

merged["registration_date"] = (
    pd.to_datetime(
        merged["registration_date"]
    )
)

merged["month"] = (
    merged["registration_date"]
    .dt.month
)

merged["year"] = (
    merged["registration_date"]
    .dt.year
)

merged.to_csv(
    "clean_registration_dataset.csv",
    index=False,
    encoding="utf-8"
)

print("Dataset cleaned successfully")
print(
    merged["payment_status"]
    .value_counts()
)

print(
    merged["department"]
    .value_counts()
)

print(
    merged.groupby(
        "program"
    )["age"]
    .mean()
)
avg = (
    merged
    .groupby("program")["age"]
    .mean()
)
monthly = (
    merged
    .groupby("month")
    .size()
)


print("\nFinal Dataset Shape:")
print(merged.shape)

print("\nMissing Values:")
print(merged.isnull().sum())

print("\nPreview:")
print(merged.head())

plt.figure(figsize=(6,4))

sns.countplot(
    data=merged,
    x="payment_status"
)

plt.title("Payment Status Distribution")

plt.show()

plt.figure(figsize=(8,5))

sns.countplot(
    data=merged,
    x="department"
)

plt.title("Students per Department")

plt.xticks(rotation=45)

plt.show()

plt.figure(figsize=(8,5))

sns.histplot(
    merged["age"],
    bins=10
)

plt.title("Age Distribution")

plt.show()

monthly = (
    merged
    .groupby("month")
    .size()
)

plt.figure(figsize=(8,5))

monthly.plot(
    kind="line",
    marker="o"
)

plt.title(
    "Student Registration by Month"
)

plt.xlabel("Month")

plt.ylabel("Students")

plt.show()