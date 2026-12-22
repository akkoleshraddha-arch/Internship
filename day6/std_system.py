def fun():
    std_management ={
        "name":"Rani",
        "marks":80
        
    }
    for i in std_management:
        print(f"{i} :{std_management[i]}")
    std_management['name']="Shraddha"
    std_management['marks']=78
    print(f"after addint new student: {std_management}")
    


fun()        