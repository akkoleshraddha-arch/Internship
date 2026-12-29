from database import execute_query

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