students = [
    {"name": "Devuty", "cgpa": 9.31},
    {"name": "Rahul", "cgpa": 7.5},
    {"name": "Priya", "cgpa": 8.9},
]

# Sort by CGPA
sorted_students = sorted(students, key=lambda x: x["cgpa"])

for s in sorted_students:
    print(f"{s['name']}: {s['cgpa']}")