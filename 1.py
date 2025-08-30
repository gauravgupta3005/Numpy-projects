# Generating marks for 5 students in 4 subjects using 
import numpy as np

marks=np.random.randint(0,101,size=(5,4))
print("Marks of Students (rows=students, columns=subjects):\n", marks)

# Calculate
# Total & average marks per student.
total=np.sum(marks, axis=1)
print("Total marks per student: ",total)

avg_marks=np.mean(marks, axis=1)
print("Avg marks per student: ",avg_marks)

# Class average per subject.
avg_per_subj=np.mean(marks, axis=0)
print("Class avg per subject: ",avg_per_subj)

# Topper and lowest scorer.
# 4. Find the Topper
topper_index = np.argmax(total)
print(f"Topper: Student {topper_index+1} with {total[topper_index]} marks")

lowest_index = np.argmin(total)
print(f"Lowest Scorer: Student {topper_index+1} with {total[lowest_index]} marks")

# Count students who passed all subjects (marks ≥ 35).
passed= np.all(marks >= 35, axis=1)
print("Pass Status (True=Pass, False=Fail):", passed)

# Count how many passed
passed_students = np.sum(passed)
print(f"Total Students Passed: {passed}/{marks}")

# Bonus: Assign grades (A, B, C, Fail) based on average.
# A: >= 80, B: 60-79, C: 40-59, F: below 40
grades = np.array(["A" if avg >= 80 else "B" if avg >= 60 else "C" if avg >= 40 else "F" for avg in avg_marks])
print("Grades:", grades)
