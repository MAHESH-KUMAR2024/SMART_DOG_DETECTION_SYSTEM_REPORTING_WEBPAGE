from flask import Flask, request, jsonify
import openpyxl
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Create necessary directories and files if they don't exist
uploads_dir = 'uploads'
excel_file = 'user_details.xlsx'

if not os.path.exists(uploads_dir):
    os.makedirs(uploads_dir)

if not os.path.exists(excel_file):
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "User Details"
    sheet.append(["Name", "Email", "Message", "Photo"])
    workbook.save(excel_file)

@app.route('/save_user_details', methods=['POST'])
def save_user_details():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    photo = request.files['photo']

    # Save the photo
    photo_filename = secure_filename(photo.filename)
    photo_path = os.path.join(uploads_dir, photo_filename)
    photo.save(photo_path)

    # Save the details to Excel
    workbook = openpyxl.load_workbook(excel_file)
    sheet = workbook.active
    sheet.append([name, email, message, photo_path])
    workbook.save(excel_file)

    return jsonify({"status": "success"})

if __name__ == '__main__':
    app.run(debug=True)