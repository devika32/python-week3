#Sort the same students list by NAME instead of cgpa and print the results

students = [
    {"name": "Devuty", "cgpa": 9.31},
    {"name": "Rahul", "cgpa": 7.5},
    {"name": "Priya", "cgpa": 8.9},
]
#Sorting....

# Sort by Name
sorted_students = sorted(students, key=lambda x: x["name"])

for s in sorted_students:
    print(f"{s['name']}: {s['cgpa']}")