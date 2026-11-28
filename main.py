# Author: Mahmoud Mabrouk
import csv
grades = []
with open("grades.csv") as f:
	for row in csv.DictReader(f):
			grades.append(int(row["grade"]))
print("average:", sum(grades) / len(grades))
print("max:", max(grades), "min:", min(grades))
import matplotlib.pyplot as plt
plt.hist(grades, bins=5, edgecolor="black")
plt.title("Student Grades - Mahmoud Mabrouk")
plt.xlabel("Grade")
plt.ylabel("Number of students")
plt.savefig("chart.png")