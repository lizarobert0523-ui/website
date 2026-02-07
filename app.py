from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import re
import os
from openpyxl import Workbook, load_workbook
from datetime import datetime

app = Flask(__name__, static_folder='public', static_url_path='')
CORS(app)

EXCEL_FILE = 'Register.xlsx'
SHEET_NAME = 'Registrations'

EMAIL_REGEX = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'


def ensure_workbook():
    """Ensure Excel file exists with headers"""
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb[SHEET_NAME] if SHEET_NAME in wb.sheetnames else wb.active
        return wb, ws
    
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET_NAME
    ws.append(['Овог', 'Нэр', 'Утасны дугаар', 'Имэйл', 'Бүртгэсэн цаг'])
    wb.save(EXCEL_FILE)
    return wb, ws


@app.route('/')
def index():
    return send_from_directory(os.path.join(os.path.dirname(__file__), 'public'), 'index.html')


@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    surname = data.get('surname', '').strip()
    name = data.get('name', '').strip()
    phone = data.get('phone', '').strip()
    email = data.get('email', '').strip()
    
    # Validate required fields
    if not all([surname, name, phone, email]):
        return jsonify({'ok': False, 'message': 'Бүх талбаруудыг бөглөнө үү.'}), 400
    
    # Validate email format
    if not re.match(EMAIL_REGEX, email):
        return jsonify({'ok': False, 'message': 'Имэйл формат буруу. Жишээ: example@domain.com'}), 400
    
    try:
        wb, ws = ensure_workbook()
        ws.append([surname, name, phone, email, datetime.now().isoformat()])
        wb.save(EXCEL_FILE)
        return jsonify({'ok': True, 'message': 'Бүртгэл амжилттай хийгдлээ.'})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'ok': False, 'message': 'Серверийн алдаа.'}), 500


if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')
