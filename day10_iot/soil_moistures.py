from database import execute_query
from database import execute_select_query
class soil_moisture:
    def __init__(self,sensor_id=0,moisture_level=0.0):
        self.__sensor_id=sensor_id
        self.__moisture_level=moisture_level

    def accept_soil_moisture(self):
        self.__sensor_id=int(input("Enter sensor_id:"))
        self.__moisture_level=float(input("Enter moisture_level:"))

    def desplay_soil_moisture(self):
        print(self.__sensor_id,self.__moisture_level)
        


    def add_soil_moisture(self):
        self.accept_soil_moisture()
        query=f"\
        insert into soil_moisture(sensor_id,moisture_level) values(\
        {self.__sensor_id},\
        {self.__moisture_level}\
         );"
        execute_query(query)            

    def update_record(self):
        sensor_id=int(input("enter the update id: "))
        moisture_level=float(input("enter the moiture_level :"))
        query=f"update soil_moiture set moiture_level= {moisture_level} where sensor_id={sensor_id};"
        #execute_query(query)    

    def delete_record(self):
            sensor_id=int(input("enter the delete id: "))
            
            query=f"delete from soil_moiture  where sensor_id={sensor_id};"
            #execute_query(query)  
            print(f"deleted successfully ...") 
            #execute_query(query)  

            
    def check_threshold(self):
        self.__moisture_level= float(input("enter the threshold  moisture_level :"))
        query= f"select *from soil_moisture where moisture_level <{self.__moisture_level};" 
        data=execute_select_query(query)
        print(f"record below threshold level: ")
        for i in data:
             print(i)