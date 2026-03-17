students = {}

def add_student(name,marks):
    students[name] = marks
    print("student added")

def display_student():
    for name, marks in students.items():
        print(name, ":", marks)

add_student("kalpana", 85)
add_student("Anitha", 90)

display_student()