
import json

with open("operations.json","r")as f:
    data = json.load(f)

students = ["Student 1" , "Student 2"]
subjects = ["Maths", "Physics" , "Chemistry"]

def total_marks(student):
    s = data[student]
    total = 0
    for subject in subjects:
        total += s[subject]
    return total

def avg_marks(student):
    average = total_marks(student)/len(subjects)
    return average

def highest_scorer():
    top_student = students[0]
    top_score = total_marks(top_student)
    for student in students:
        score = total_marks(student)
        if score > top_score:
            top_student = student
            top_score = score
    return top_student
    

for student in students:
    print(f"The total marks of {student} is: {total_marks(student)}")
    print(f"The average of {student} is: {avg_marks(student):.2f}")

print(f"The top scorer is: {highest_scorer()}")


