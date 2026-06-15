import pandas as pd
import numpy as np

student_df = pd.DataFrame({
    "Name":["Saad","Ali","Ahmed","Sara","Ali"],
    "Age":[19,np.nan,18,20,np.nan],
    "Marks":[85,90,np.nan,95,90]
})

print(student_df.head())
print(student_df.info())
print(student_df.describe())

print(student_df.isnull())

#Count missing values.

print(student_df.isnull().sum())

#Fill missing Age with average age.

student_df["Age"] = student_df["Age"].fillna(student_df["Age"].mean())

print(student_df)

#Fill missing Marks with average marks.

student_df["Marks"] = student_df["Marks"].fillna(student_df["Marks"].mean())

print(student_df)

#Check duplicates.

print(student_df.duplicated())

#Remove duplicates.

student_df1 = student_df.drop_duplicates()
#Rename: Marks == Score

student_df1 = student_df1.rename(columns={
    "Marks":"Score"
})

print(student_df1)

