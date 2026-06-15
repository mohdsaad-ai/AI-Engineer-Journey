import pandas as pd

import numpy as np

df = pd.DataFrame({
    "Student":[f"S{i}" for i in range(1,11)],
    "Marks":np.random.randint(40,100,10),
    "Attendance":np.random.randint(60,100,10)
})

print(df.head())
print(df.info())
print(df.describe())
print(df.shape)

#Show topper.

top_marks = df["Marks"].max()

topper = df[df["Marks"] == top_marks]

print(topper) #Boolean Filtering + Aggregation

#Show students with Marks > 85.

print(df[df["Marks"] > 85])

#Show Attendance > 80.

print(df[df["Attendance"] > 80])

#Sort by Marks.

print(df.sort_values("Marks"))

#Calculate average marks.

print(df["Marks"].mean())