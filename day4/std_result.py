
        

def student_result(name,marks):
    if marks>=40:
        print(f"{name} has passed the exem.")
    else:
        print(f"{name} has fail the exam.")  

name=input("Enter the student name: ")
marks=int(input("Enter the student marks: "))
student_result(name,marks)          