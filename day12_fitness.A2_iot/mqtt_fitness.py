
from flask import Flask, request, jsonify

from db import execute_query, execute_select_query
from mqtt_publisher import publish_status

app = Flask(__name__)


# INSERT DATA
@app.route('/insert', methods=['POST'])
def insert():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    fields = [
        'name', 'age', 'city',
        'steps', 'pulse', 'spo2', 'body_temp'
    ]

    if any(field not in data for field in fields):
        return jsonify({"error": "Missing required fields"}), 400

    query = """
    INSERT INTO fitness_data
    (name, age, city, steps, pulse, spo2, body_temp)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = tuple(data[field] for field in fields)

    try:
        execute_query(query, values)

        publish_status("fitness/status", {"status": "inserted"})

        return jsonify({
            "message": "Data inserted successfully"
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# GET ALL DATA
@app.route('/get', methods=['GET'])
def get_all():

    query = "SELECT * FROM fitness_data"

    try:
        data = execute_select_query(query)
        return jsonify(data), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# GET DATA BY ID
@app.route('/get/<int:id>', methods=['GET'])
def get_by_id(id):

    query = "SELECT * FROM fitness_data WHERE id=%s"

    try:
        data = execute_select_query(query, (id,))

        if not data:
            return jsonify({"error": "Record not found"}), 404

        return jsonify(data[0]), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# UPDATE DATA
@app.route('/update/<int:id>', methods=['PUT'])
def update(id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    fields = [
        'name', 'age', 'city',
        'steps', 'pulse', 'spo2', 'body_temp'
    ]

    if any(field not in data for field in fields):
        return jsonify({"error": "Missing required fields"}), 400

    query = """
    UPDATE fitness_data
    SET name=%s,
        age=%s,
        city=%s,
        steps=%s,
        pulse=%s,
        spo2=%s,
        body_temp=%s
    WHERE id=%s
    """

    values = tuple(data[field] for field in fields) + (id,)

    try:
        # Check whether record exists
        existing = execute_select_query(
            "SELECT id FROM fitness_data WHERE id=%s", (id,)
        )

        if not existing:
            return jsonify({"error": "Record not found"}), 404

        execute_query(query, values)

        publish_status(
            "fitness/status",
            {"status": "updated", "id": id}
        )

        return jsonify({
            "message": "Data updated successfully"
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# DELETE DATA
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):

    query = "DELETE FROM fitness_data WHERE id=%s"

    try:
        result = execute_query(query, (id,))

        if result == 0:
            return jsonify({"error": "Record not found"}), 404

        publish_status(
            "fitness/status",
            {"status": "deleted", "id": id}
        )

        return jsonify({
            "message": "Data deleted successfully"
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=True)
