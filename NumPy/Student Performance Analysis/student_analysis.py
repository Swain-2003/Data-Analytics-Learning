import pandas as pd
import numpy as np

# Read CSV file
df = pd.read_csv("student_marks.csv")

# Convert to NumPy array
student_marks = df.iloc[:, 1:].to_numpy()

print(student_marks)

# Basic Level
# Load the CSV file into a NumPy array.

# Print the complete dataset.
print(student_marks)
# Find the total marks of all students.
Total_marks =np.sum(student_marks)
print(Total_marks)
# Find the average marks.
avg_marks=np.mean(student_marks)
print(avg_marks)
# Find the highest and lowest marks.
print(np.max(student_marks))
print(np.min(student_marks))
# Intermediate Level
# Find the total marks scored by each student.
Total_marks_eachstudent =np.sum(student_marks,axis=1)
print(Total_marks_eachstudent)
# Find the total marks obtained in each subject.
Total_marks_eachsubject =np.sum(student_marks,axis=0)
print(Total_marks_eachsubject)
# Find the average marks of each student.
Average_marks_eachstudent=np.mean(student_marks,axis=1)
print(f"The average marks of each student are: {Average_marks_eachstudent}")
# Find the average marks of each subject.
Average_marks_eachsubject=np.mean(student_marks,axis=0)
print(f"The average marks of each subject are: {Average_marks_eachsubject}")
# Find the topper (student with the highest total marks).
Topper_index=np.argmax(Total_marks_eachstudent)
print(f"The topper is Student {Topper_index + 1} with total marks of {Total_marks_eachstudent[Topper_index]}.")
# Find the subject with the highest total marks.
Higest_subject_index=np.argmax(Total_marks_eachsubject)
print(f"The subject with the higest total markk is subject {Higest_subject_index + 1} with total marks of {Total_marks_eachsubject[Higest_subject_index]}.")
# Find the subject with the lowest total marks.
Lowest_subject_index=np.argmin(Total_marks_eachsubject)
print(f"The subject with the lowest total marks is subject {Lowest_subject_index + 1} with total marks of {Total_marks_eachsubject[Lowest_subject_index]}.")


# Advanced Level
# Count the number of marks greater than 90.
count_greater_than_90=np.sum(student_marks > 90)
print(f"The number of marks greater than 90 is: {count_greater_than_90}")
# Increase all marks by 5%.
student_marks_increased = student_marks *1.05
print(f"The marks after increasing by 5% are: {student_marks_increased}")

# Display all marks greater than the overall average.
avg=np.mean(student_marks)
student_marks_greater_than_avg = student_marks[student_marks > avg]
print(f"The marks greater than the overall average of {avg} are: {student_marks_greater_than_avg}")
# Find the percentage scored by each student (out of 500).
student_percentage = (Total_marks_eachstudent /500) *100
print(f"The percentage scored by each student is: {student_percentage}")
# Sort all marks in ascending order.
marks =np.sort(student_marks, axis=None)
print(f"The marks sorted in ascending order are: {marks}")

# Sort all marks in descending order.
marks =np.sort(student_marks, axis=None)[::-1]
print(f"The marks sorted in descending order are: {marks}")
# Find the standard deviation of all marks.
Allmarks_std=np.std(student_marks)
print(f"The standard deviation of all marks is: {Allmarks_std}")
# Find the variance of all marks.
Allmarks_variance=np.var(student_marks)
print(f"The variance of all marks is: {Allmarks_variance}")

# Bonus Questions (Very Good for Practice)

# Find the student who scored the highest in Maths.
higest_math=np.argmax(student_marks[:,1])
print(f"The student who scored the highest in Maths is Student {higest_math + 1} with a score of {student_marks[higest_math, 1]}.")
# Find the student who scored the lowest in Science.
lowest_science=np.argmin(student_marks[:,2])
print(f"The  student who scored the lowest in science is stduent {lowest_science + 1} with a score of {student_marks[lowest_science, 2]}.")
# Count how many students scored above 80 in English.
count = np.sum(student_marks[:,0] > 80)

print(count)
# Find students whose total marks are greater than 430.
student_above_430 =np.where(Total_marks_eachstudent > 430)[0]
print(f"The students whose total marks are greater than 430 are: {student_above_430 + 1}")
# Find the difference between the highest and lowest total marks.
student_diffrence =np.max(Total_marks_eachstudent) - np.min(Total_marks_eachstudent)
print(f"The difference between the highest and lowest total marks is: {student_diffrence}")
# Calculate the grade of each student:
# A → 90 and above
# B → 80–89
# C → 70–79
# D → Below 70

student_average = np.mean(student_marks, axis=1)

for i, avg in enumerate(student_average):
    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    else:
        grade = "D"

    print(df.iloc[i,0], grade)


# Find how many students passed all subjects (assume pass mark is 40).
All_passed_students = np.all(student_marks >= 40, axis=1)
num_passed_students = np.sum(All_passed_students)
print(f"The number of students who passed all subjects is: {num_passed_students}")
# Find the subject in which students scored the highest average.
Higeht_avg_subject=np.argmax(Average_marks_eachsubject)
print(f"The subject in which students scored the highest average is subject {Higeht_avg_subject + 1} with an average of {Average_marks_eachsubject[Higeht_avg_subject]}.")
# Find the student with the highest percentage.
student_total=np.sum(student_marks, axis=1)
percentage =(student_total / 500) * 100
highest_percentage_index=np.argmax(percentage)
print(f"The student with the highest percentage is Student {highest_percentage_index + 1} with a percentage of {percentage[highest_percentage_index]}.")


# Display all students whose percentage is greater than 85%.
student_total=np.sum(student_marks, axis=1)
percentage =(student_total / 500) * 100
print(f"The students whose percentage is greater than 85% are: {np.where(percentage > 85)[0] + 1}")