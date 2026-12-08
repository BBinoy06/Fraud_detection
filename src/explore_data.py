import pandas as pd
df = pd.read_csv("../data/creditcard.csv")
print(df.head())
print(df.shape)
print(df.info())
print(df.isnull().sum())
print(df["Class"].value_counts())
print(df["Class"].value_counts(normalize=True) * 100)
print(df.duplicated().sum())
print(df[df.duplicated()].head())
print(df[df.duplicated()]["Class"].value_counts())
print(df[df.duplicated()]["Class"].value_counts(normalize=True) * 100)
df_clean = df.drop_duplicates()

print("Original dataset:", df.shape)
print("Cleaned dataset:", df_clean.shape)
print("Fraud cases before:", df["Class"].sum())
print("Fraud cases after:", df_clean["Class"].sum())
df = df_clean
