from soil_moistures import soil_moisture
from database import execute_select_query


query="select * from soil_moisture;"
logs=execute_select_query(query)
print(f"soil_moisture log",logs)



s2=soil_moisture()
while True:
    print(f"soil moiture management......")
    print("1.create record")
    print("2.read record")
    print("3.update record")
    print("4.delete record")
    print(f"5.check threshold")
    print("6.exit")

    choice=int(input("enter your choice :"))
    if choice==1:
        s2.add_soil_moisture()
    elif choice==2:
         s2.desplay_soil_moisture()
    elif choice==3:
         s2.update_record()
    elif choice==4:
         s2.delete_record()
    elif choice==5:
         s2.check_threshold()
         s2.desplay_soil_moisture()
    elif choice==6:     
         print(f"thank you...!!")
         break
    else:
         print(f"invalid choice..")