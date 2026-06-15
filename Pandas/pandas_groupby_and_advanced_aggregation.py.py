import pandas as pd

employee_df = pd.DataFrame({
    "Name":["A","B","C","D","E","F"],
    "Department":["IT","HR","IT","Sales","HR","Sales"],
    "Salary":[50000,45000,60000,55000,48000,65000]
})
print(employee_df.info())
print(employee_df.head())
print(employee_df.describe())

#Average salary by department

print(employee_df.groupby("Department")["Salary"].mean())

#Total salary by department

print(employee_df.groupby("Department")["Salary"].sum())

#Highest salary by department

print(employee_df.groupby("Department")["Salary"].max())

#Employee count by department

print(employee_df.groupby("Department")["Name"].count())


#together using agg().

print(employee_df.groupby("Department")["Salary"].agg(
    ["mean","max","min","count"]
))

#Sort departments by average salary.

print(employee_df.groupby("Department")["Salary"].mean().sort_values(
    ascending=False
))
