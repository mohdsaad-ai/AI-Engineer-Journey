#Employee Performance Analysis

import numpy as np

employees = np.array([
    [80,85,90],
    [65,70,68],
    [95,98,99],
    [50,55,60],
    [88,84,86]
])

#rows = employees
#columns = quarterly ratings

#Average Rating of Each Employee

avg_ratings = np.mean(employees, axis = 1)
print(avg_ratings)

#Best Employee

best_employee  = np.argmax(avg_ratings)
print(best_employee)

#Lowest Rated Employee

lowest_rating = np.argmin(avg_ratings)
print(lowest_rating)

#Ratings Above 85

high_ratings = avg_ratings[avg_ratings > 85]
print(high_ratings)

#Overall Highest Rating

print(np.max(employees))