import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "Experience":[1,2,3,4,5],
    "Salary":[25000,35000,45000,55000,65000]
})

print(df)

# Feature
x = df[["Experience"]]

# Label
y = df["Salary"]

# Create model
model = LinearRegression()

# Train model
model.fit(x,y)

# Predict salary for 6 years experience
print(model.predict([[6]]))