def fun():
    student = {
        "Name" : "Ram",
        "Age" : 24,
        "Roll_number" : 101,
        "Marks" :90,    
        }
    for i in student:
         print(f"{i} :{ student[i]}")
    student['Marks'] = 80
    print(f"student after update ={student}")
    student['Grade'] = 'A'
    print(f"student after adding ={student}")
fun()

    