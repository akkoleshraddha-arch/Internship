from flask import Flask, request
from database import execute_query,execute_select_query

srv=Flask(__name__)

@srv.get('/')
def homepage():
    return"IOT Application -office automation"

@srv.post('/addreadings')
def add_readings():
    id=request.form.get('id')
    temp=request.form.get('temp')
    humidity=request.form.get('humidity')

    query=f"insert into sensor_readings(id,temp,humidity) \
    values(\
     '{id}',\
     '{temp}',\
     '{humidity}'\
        );"
    execute_query(query)
    return f"new sensor with id {id} is added successfully."

@srv.get('/getreadings')
def get_readings():
        query="select * from sensor_readings;"
        senser=execute_select_query(query)
        return f"list of sensors:{senser}"

@srv.put('/putreadings')
def put_readinges():
        id=request.form.get('id')
        temp=request.form.get('temp')
        query=f"update sensor_readings set temp={temp} where id={id};"
        execute_query(query)
        return f"sensor  temp with  {id} is updated."

@srv.delete('/deletereadings')
def delete_readinges():
      id=request.form.get('id')
      query=f"delete from sensor_readings where id ={id};"
      execute_query(query)
      return f"sensor with id {id} is deleted successfuly."

@srv.get('/select')
def threshold():
      threshold=request.form.get('threshold')
      query=f"select * from sensor_readings where temp<={threshold};"
      senser=execute_select_query(query)
      return f"sensor readings below threshold:{senser}"

if __name__ == '__main__':
      srv.run(host='0.0.0.0',port=4000,debug=True)
      


