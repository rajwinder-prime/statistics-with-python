import matplotlib.pyplot as plt
subjects = ["Maths", "Stats", 'Algebra", "Analysis", "Geometry"]
marks = [85, 90, 78, 88, 82]
plt.bar(subjects, marks)
plt.title("Marks in Different subjects")
plt.xlabel(" Subjects")
plt.ylabel("Marks")
plt.show()
