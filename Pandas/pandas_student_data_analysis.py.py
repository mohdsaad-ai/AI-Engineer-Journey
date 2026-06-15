import pandas as pd

data = {
    "Name": ["Faizan Qureshi", "Mohd Atif", "Alfaiz Khan", "Sameer Khan", "Mohd Zeeshan"],
    "Age": [19, 21, 22, 20, 18],
    "Maths": [63, 71, 65, 55, 68],
    "Science": [87, 65, 74, 62, 51],
    "English": [55, 59, 74, 49, 51]
}

df = pd.DataFrame(data)
print(df)

print(df["Name"])
print(df["Maths"])

print(df.describe())

print(df.info())

df["Total"] = df["Maths"] + df["Science"] + df["English"]

print(df)
