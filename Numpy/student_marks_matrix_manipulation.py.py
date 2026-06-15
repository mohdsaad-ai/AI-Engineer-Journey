# #Student Performance Analysis

import numpy as np

marks = np.array([
    [78, 85, 90],
    [65, 70, 72],
    [92, 95, 98],
    [45, 55, 60],
    [88, 82, 91]
])

#Rows = students
#Columns = subjects

print(marks.shape)

#Average Marks of Each Student

avg_marks = np.mean(marks, axis = 1)

print(avg_marks)

#Average Marks of Each Subject

subject_avg = np.mean(marks, axis = 0)

print(subject_avg)

#Top Student

top_student = np.argmax(avg_marks)

print(top_student)

#Useful Function: argmax()

# arr = np.array([10,20,90,40])

# print(np.argmax(arr))

# #Useful Function: argmin()

# print(np.argmin(arr))