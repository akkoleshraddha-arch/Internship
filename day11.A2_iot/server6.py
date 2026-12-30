from flask import Flask, request
from database import execute_query,execute_select_query

srv=Flask(__name__)

@srv.get('/')
def homepage():
    return"IOT Application -office automation"

@srv.post('/addreadings')
def add_readings():
    sensor_id=request.form.get('sensor_id')
    moisture_level=request.form.get('moisture_level')
   # humidity=request.form.get('humidity')

    query=f"insert into soil_moisture(sensor_id,moisture_level) \
    values(\
     '{sensor_id}',\
     '{moisture_level}'\
    );"
    execute_query(query)
    return f"new sensor with id {sensor_id} is added successfully."

@srv.get('/getreadings')
def get_readings():
        query="select * from soil_moisture;"
        sensor=execute_select_query(query)
        return f"list of sensors:{sensor}"

@srv.put('/putreadings')
def put_readinges():
        sensor_id=request.form.get('sensor_id')
        moisture_level=request.form.get('moisture_level')
        query=f"update soil_moisture set moisture_level={moisture_level} where sensor_id={sensor_id};"
        execute_query(query)
        return f"sensor  moisture_level with  {sensor_id} is updated."

@srv.delete('/deletereadings')
def delete_readinges():
      sensor_id=request.form.get('sensor_id')
      query=f"delete from soil_moisture where sensor_id ={sensor_id};"
      execute_query(query)
      return f"sensor with id {sensor_id} is deleted successfuly."

@srv.get('/select')
def threshold():
      threshold=request.form.get('threshold')
      query=f"select * from soil_moisture where moisture_level<={threshold};"
      sensor=execute_select_query(query)
      return f"sensor readings below threshold:{sensor}"

if __name__ == '__main__':
      srv.run(host='0.0.0.0',port=4000,debug=True)
      


