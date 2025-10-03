from flask import Flask, request, render_template, flash, redirect, url_for, jsonify
import os
import cv2
import easyocr
import re
from PIL import Image
import numpy as np
from werkzeug.utils import secure_filename
import uuid
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_phone_number(image_path):
    reader = easyocr.Reader(['en'])
    
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    results = reader.readtext(gray)
    
    phone_patterns = [
        r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
        r'\b\(\d{3}\)\s?\d{3}[-.\s]?\d{4}\b',
        r'\b\d{10}\b'
    ]
    
    extracted_text = ' '.join([result[1] for result in results])
    
    for pattern in phone_patterns:
        matches = re.findall(pattern, extracted_text)
        if matches:
            phone = re.sub(r'[^\d]', '', matches[0])
            if len(phone) == 10:
                return f"({phone[:3]}) {phone[3:6]}-{phone[6:]}"
    
    return extracted_text.strip()

def process_drug_screening_image(image_path):
    image = cv2.imread(image_path)
    
    processed_image = cv2.convertScaleAbs(image, alpha=1.2, beta=10)
    
    return processed_image

def save_processed_files(front_image, back_image, phone_number, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    unique_id = str(uuid.uuid4())[:8]
    
    front_filename = f"drugscreening_front_{timestamp}_{unique_id}.jpg"
    back_filename = f"drugscreening_back_{timestamp}_{unique_id}.jpg"
    phone_filename = f"phone_number_{timestamp}_{unique_id}.txt"
    
    front_path = os.path.join(output_folder, front_filename)
    back_path = os.path.join(output_folder, back_filename)
    phone_path = os.path.join(output_folder, phone_filename)
    
    cv2.imwrite(front_path, front_image)
    cv2.imwrite(back_path, back_image)
    
    with open(phone_path, 'w') as f:
        f.write(f"Phone Number: {phone_number}\n")
        f.write(f"Processed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    return {
        'front_image': front_path,
        'back_image': back_path,
        'phone_file': phone_path,
        'phone_number': phone_number
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_images():
    if 'front_image' not in request.files or 'back_image' not in request.files:
        flash('Both front and back images are required')
        return redirect(url_for('index'))
    
    front_file = request.files['front_image']
    back_file = request.files['back_image']
    output_folder = request.form.get('output_folder', 'processed_documents')
    
    if front_file.filename == '' or back_file.filename == '':
        flash('Please select both images')
        return redirect(url_for('index'))
    
    if not (allowed_file(front_file.filename) and allowed_file(back_file.filename)):
        flash('Invalid file type. Please upload images only.')
        return redirect(url_for('index'))
    
    try:
        temp_dir = 'temp'
        if not os.path.exists(temp_dir):
            os.makedirs(temp_dir)
        
        front_filename = secure_filename(front_file.filename)
        back_filename = secure_filename(back_file.filename)
        
        front_temp_path = os.path.join(temp_dir, f"front_{front_filename}")
        back_temp_path = os.path.join(temp_dir, f"back_{back_filename}")
        
        front_file.save(front_temp_path)
        back_file.save(back_temp_path)
        
        phone_number = extract_phone_number(back_temp_path)
        
        front_processed = process_drug_screening_image(front_temp_path)
        back_processed = process_drug_screening_image(back_temp_path)
        
        result = save_processed_files(front_processed, back_processed, phone_number, output_folder)
        
        os.remove(front_temp_path)
        os.remove(back_temp_path)
        
        flash(f'Successfully processed images! Phone number extracted: {phone_number}')
        return render_template('result.html', result=result)
        
    except Exception as e:
        flash(f'Error processing images: {str(e)}')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)