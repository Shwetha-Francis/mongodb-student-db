from pymongo import MongoClient 
import json

client = MongoClient("mongodb://localhost:27017/")
db = client["StudentDB"] #database named StudentDB.
collection = db["Students"]#collection named students

student_data = [
    {"studentId": 1, "name": "Alice Johnson", "age": 20, "gender": "F", "course": "Data Science", "marks": 82, "city": "Kochi", "email": "alice.johnson@example.com", "enrolledYear": 2024},
    {"studentId": 2, "name": "Bob Mathew", "age": 21, "gender": "M", "course": "AI", "marks": 74, "city": "Thiruvananthapuram", "email": "bob.mathew@example.com", "enrolledYear": 2024},
    {"studentId": 3, "name": "Charan Nair", "age": 22, "gender": "M", "course": "Web Development", "marks": 68, "city": "Alappuzha", "email": "charan.nair@example.com", "enrolledYear": 2023},
    {"studentId": 4, "name": "Diya Varghese", "age": 19, "gender": "F", "course": "Cybersecurity", "marks": 91, "city": "Kochi", "email": "diya.varghese@example.com", "enrolledYear": 2024},
    {"studentId": 5, "name": "Eshan Pillai", "age": 23, "gender": "M", "course": "Data Science", "marks": 55, "city": "Kozhikode", "email": "eshan.pillai@example.com", "enrolledYear": 2023},
    {"studentId": 6, "name": "Farah Khan", "age": 20, "gender": "F", "course": "AI", "marks": 88, "city": "Bengaluru", "email": "farah.khan@example.com", "enrolledYear": 2024},
    {"studentId": 7, "name": "Gautam Menon", "age": 21, "gender": "M", "course": "Web Development", "marks": 79, "city": "Kochi", "email": "gautam.menon@example.com", "enrolledYear": 2023},
    {"studentId": 8, "name": "Hannah Iyer", "age": 22, "gender": "F", "course": "Cybersecurity", "marks": 64, "city": "Thiruvananthapuram", "email": "hannah.iyer@example.com", "enrolledYear": 2022},
    {"studentId": 9, "name": "Ishaan George", "age": 20, "gender": "M", "course": "Data Science", "marks": 72, "city": "Alappuzha", "email": "ishaan.george@example.com", "enrolledYear": 2024},
    {"studentId": 10, "name": "Jiya Thomas", "age": 21, "gender": "F", "course": "AI", "marks": 95, "city": "Kochi", "email": "jiya.thomas@example.com", "enrolledYear": 2023},
    {"studentId": 11, "name": "Kiran Das", "age": 23, "gender": "M", "course": "Web Development", "marks": 83, "city": "Kozhikode", "email": "kiran.das@example.com", "enrolledYear": 2022},
    {"studentId": 12, "name": "Lakshmi Mohan", "age": 22, "gender": "F", "course": "Cybersecurity", "marks": 47, "city": "Kochi", "email": "lakshmi.mohan@example.com", "enrolledYear": 2024},
    {"studentId": 13, "name": "Manu Joseph", "age": 20, "gender": "M", "course": "Data Science", "marks": 38, "city": "Thiruvananthapuram", "email": "manu.joseph@example.com", "enrolledYear": 2022},
    {"studentId": 14, "name": "Neha Reddy", "age": 21, "gender": "F", "course": "AI", "marks": 66, "city": "Bengaluru", "email": "neha.reddy@example.com", "enrolledYear": 2023},
    {"studentId": 15, "name": "Omar Shaikh", "age": 22, "gender": "M", "course": "Web Development", "marks": 92, "city": "Kochi", "email": "omar.shaikh@example.com", "enrolledYear": 2024}
]

collection.insert_many(student_data) #dataset with 15 students record inserted to the collection

# Basic Queries

print("All student record") 
for student in collection.find():
   print(student)

print("\nStudents in AI course:")
for student in collection.find({"course": "AI"}):
    print(student)

print("\nStudents with marks > 75:") 
for student in collection.find({"marks": {"$gt": 75}}):
    print(student)

print("\nStudents from Kochi:")
for student in collection.find({"city": "Kochi"}):
    print(student)

# Update and Delete Operations

print("\nUpdating Charan Nair’s email") 
collection.update_one({"studentId": 3}, {"$set": {"email": "charan.nair@university.edu"}})

print("\nIncreasing marks by +10 for AI students")
collection.update_many({"course": "AI"}, [{"$set": {"marks": {"$min": [{"$add": ["$marks", 10]}, 100]}}}])

print("\nDeleting students with marks < 40...")
collection.delete_many({"marks": {"$lt": 40}})

# Aggregation and Analysis

print("\nCount of students per course:")
for row in collection.aggregate([{"$group": {"_id": "$course", "count": {"$sum": 1}}}]):
    print(row)

print("\nAverage marks per course:")
for row in collection.aggregate([{"$group": {"_id": "$course", "avgMarks": {"$avg": "$marks"}}}]):
    print(row)

print("\nTop 3 students by marks:")
for student in collection.find().sort("marks", -1).limit(3):
    print(student)

print("\nAll students sorted by marks (desc):")
for student in collection.find().sort("marks", -1):
    print(student)

# Export
print("\nExporting dataset to students_export.json...")
students_list = list(collection.find({}, {"_id": 0}))  # remove MongoDB _id
with open("students_export.json", "w") as f:
    json.dump(students_list, f, indent=2)


