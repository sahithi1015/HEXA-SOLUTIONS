students = {
 "John": 85,
 "Anna": 92,
 "Peter": 78,
 "Mike": 88,
 "Linda": 95
}
print("Student Names:")
print(students.keys())
print("\nMarks:")
print(students.values())
highest = max(students, key=students.get)
print("\nHighest Marks Student:")
print(highest, ":", students[highest])
