import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.DataFrame({
    "Distance":[1,2,3,4],
    "Fare":[50,70,90,110]
})

x = data[["Distance"]]
y = data["Fare"]

model = LinearRegression()
model.fit(x,y)

new_distance = [[6]]
print(model.predict(new_distance))