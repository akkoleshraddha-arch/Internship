from soil_moistures import soil_moisture
from database import execute_select_query

v2=soil_moisture()
v2.add_soil_moisture()

query="select * from soil_moisture;"
logs=execute_select_query(query)
print(f"soil_moisture log",logs)