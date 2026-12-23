def attendance():
    
    monday = {"Rahul", "Priya", "Amit", "Sneha"}
    tuesday = {"Priya", "Amit", "Rohan", "Neha"}

    
    print("Monday Attendance:", monday)
    print("Tuesday Attendance:", tuesday)

    
    both = monday.intersection(tuesday)
    print("\nStudents attended both days:", both)


    only_monday = monday.difference(tuesday)
    print("Students attended only Monday:", only_monday)

    
    only_tuesday = tuesday.difference(monday)
    print("Students attended only Tuesday:", only_tuesday)

    
    all_students = monday.union(tuesday)
    print("All unique students:", all_students)

    
    one_day = monday.symmetric_difference(tuesday)
    print("Students attended only one day:", one_day)
    
attendance()