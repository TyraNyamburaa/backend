student_name = input("Enter student name: ")
backend_marks = int(input("Enter Backend marks: "))
frontend_marks = int(input("Enter Frontend marks: "))
design_marks = int(input("Enter Design marks: "))

def average():
    avg = (frontend_marks + backend_marks + design_marks)/3
    return avg 

def grading():
    student_average = average()

    if student_average >= 80:
        return "A"
    elif student_average >= 70:
        return "B"
    elif student_average >= 60:
        return "C"
    elif student_average >= 50:
        return "D"
    else:
        return "E"
    
def student_dictionary():
    student_report = {
        "name": student_name,
        "Backend": backend_marks,
        "Frontend": frontend_marks,
        "Design": design_marks,
        "average": average(),
        "grade": grading()
    }

    print(student_report)

student_dictionary()