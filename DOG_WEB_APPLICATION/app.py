from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# MySQL Confi
app.config["MYSQL_HOST"] = ""
app.config["MYSQL_USER"] = ""
app.config["MYSQL_PASSWORD"] = "" 
app.config["MYSQL_DB"] = ""

mysql = MySQL(app)

UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/request_rescue", methods=["POST"])
def request_rescue():
    try:
        if "image" not in request.files or "location" not in request.form or "phone" not in request.form:
            return jsonify({"message": "Missing data"}), 400

        image = request.files["image"]
        location = request.form["location"]
        phone = request.form["phone"]

        image_path = os.path.join(app.config["UPLOAD_FOLDER"], image.filename)
        image.save(image_path)

        cursor = mysql.connection.cursor()
        cursor.execute("INSERT INTO rescue_requests (image_path, location, phone_number) VALUES (%s, %s, %s)",
                       (image_path, location, phone))
        mysql.connection.commit()
        cursor.close()

        return jsonify({"message": "Rescue request submitted successfully!"})

    except Exception as e:
        return jsonify({"message": "Upload failed", "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
