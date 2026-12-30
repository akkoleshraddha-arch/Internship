from flask import Flask,request, jsonify
from database1 import execute_query,execute_select_query

srv=Flask(__name__)

@srv.get('/')
def homepage():
    return " <html><body><h1>smart_home sensor_data readinges</h1></body></html>"

@srv.route('/sensor', methods=['GET','POST','PUT','DELETE'])
def sensor_readings():
    if request.method == 'GET':
        query="select * from sensor_data;"
        data=execute_select_query(query)
        msg = f"{data}"

    elif request.method =='POST':
        id=request.get_json().get('id')
        light=request.get_json().get('light')
        fan=request.get_json().get('fan')
        temp=request.get_json().get('temp')
        query=f"insert into sensor_data(id,light,fan,temp) values({id},'{light}','{fan}',{temp});"
        execute_query(query)
        msg="data is added into table."

    elif request.method == 'PUT':
        id=request.get_json().get('id')
        temp=request.get_json().get('temp')
        query=f"update sensor_data set temp={temp}where id ={id};"
        execute_query(query)
        msg="data is updated "

    elif request.method == 'DELETE':
        id=request.get_json().get('id')
        query=f"delete from sensor_data where id={id};"
        execute_query(query)
        msg="data for sensor are deleted. "

    custom_response={
                    "response_code":200,
                    "response msg":"ok",
                     "msg":msg
            }  
    return jsonify(custom_response)

@srv.route('/status',methods=['GET'])
def status():
        query=f"select light,fan,temp from sensor_data order by id desc limit 1"
        data=execute_query(query)
        if data:
            msg ={"light_status":data[0][0],
                  "fan_status":data[0][1],
                  "current_temp":data[0][2]
                  }
        else:
            msg={"message":"no sensor data available"}
        return jsonify(msg)    
       
           

if __name__ == '__main__':
    srv.run(host='0.0.0.0',port=5000,debug=True)      

