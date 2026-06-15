import numpy as np


#Challenge Project (AI Engineer Level)

scores = np.random.randint(40,100,(10,5))
print(scores)

#This creates:
#10 students
#5 subjects

print(np.shape(scores))

scores_avg = np.mean(scores, axis = 1)#average of each student

print(scores_avg)

topper = np.argmax(scores_avg)#topper
print(topper)

lowest_performer = np.argmin(scores_avg)#Lowest Performer
print(lowest_performer)

high_marks = scores[scores > 90]#marks above 90
print(high_marks)

good_performers = scores_avg[scores_avg > 75]#students with average above 75
print(good_performers)
