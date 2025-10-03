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
import tempfile
import firebase_admin
from firebase_admin import credentials, storage
from functions_framework import create_app

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Initialize Firebase Admin SDK
if not firebase_admin._apps:
    firebase_admin.initialize_app()

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_phone_number(image_path):
    try:
        reader = easyocr.Reader(['en'])
        
        image = cv2.imread(image_path)
        if image is None:
            return "No se pudo leer la imagen"
            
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
        
        return extracted_text.strip() if extracted_text.strip() else "No se encontró número telefónico"
    except Exception as e:
        return f"Error al extraer número: {str(e)}"

def process_drug_screening_image(image_path):
    try:
        image = cv2.imread(image_path)
        if image is None:
            return None
        processed_image = cv2.convertScaleAbs(image, alpha=1.2, beta=10)
        return processed_image
    except Exception as e:
        print(f"Error processing image: {e}")
        return None

def save_to_firebase_storage(image_data, filename, folder="drug-screening"):
    try:
        bucket = storage.bucket()
        blob = bucket.blob(f"{folder}/{filename}")
        
        # Convert image to bytes
        _, buffer = cv2.imencode('.jpg', image_data)
        blob.upload_from_string(buffer.tobytes(), content_type='image/jpeg')
        
        # Make the blob publicly viewable
        blob.make_public()
        return blob.public_url
    except Exception as e:
        print(f"Error uploading to Firebase Storage: {e}")
        return None

def save_text_to_firebase_storage(text_content, filename, folder="drug-screening"):
    try:
        bucket = storage.bucket()
        blob = bucket.blob(f"{folder}/{filename}")
        blob.upload_from_string(text_content, content_type='text/plain')
        blob.make_public()
        return blob.public_url
    except Exception as e:
        print(f"Error uploading text to Firebase Storage: {e}")
        return None

@app.route('/drug-screening/')
def index():
    return render_template('index.html')

@app.route('/drug-screening/process', methods=['POST'])
def process_images():
    if 'front_image' not in request.files or 'back_image' not in request.files:
        flash('Both front and back images are required')
        return redirect(url_for('index'))
    
    front_file = request.files['front_image']
    back_file = request.files['back_image']
    
    if front_file.filename == '' or back_file.filename == '':
        flash('Please select both images')
        return redirect(url_for('index'))
    
    if not (allowed_file(front_file.filename) and allowed_file(back_file.filename)):
        flash('Invalid file type. Please upload images only.')
        return redirect(url_for('index'))
    
    try:
        # Create temporary files
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as front_temp:
            front_file.save(front_temp.name)
            front_temp_path = front_temp.name
            
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as back_temp:
            back_file.save(back_temp.name)
            back_temp_path = back_temp.name
        
        # Extract phone number
        phone_number = extract_phone_number(back_temp_path)
        
        # Process images
        front_processed = process_drug_screening_image(front_temp_path)
        back_processed = process_drug_screening_image(back_temp_path)
        
        if front_processed is None or back_processed is None:
            flash('Error processing images')
            return redirect(url_for('index'))
        
        # Generate unique filenames
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        
        front_filename = f"drugscreening_front_{timestamp}_{unique_id}.jpg"
        back_filename = f"drugscreening_back_{timestamp}_{unique_id}.jpg"
        phone_filename = f"phone_number_{timestamp}_{unique_id}.txt"
        
        # Upload to Firebase Storage
        front_url = save_to_firebase_storage(front_processed, front_filename)
        back_url = save_to_firebase_storage(back_processed, back_filename)
        
        # Create phone number text content
        phone_content = f"Phone Number: {phone_number}\nProcessed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        phone_url = save_text_to_firebase_storage(phone_content, phone_filename)
        
        # Clean up temporary files
        os.unlink(front_temp_path)
        os.unlink(back_temp_path)
        
        result = {
            'front_image': front_url,
            'back_image': back_url,
            'phone_file': phone_url,
            'phone_number': phone_number
        }
        
        flash(f'Successfully processed images! Phone number extracted: {phone_number}')
        return render_template('result.html', result=result)
        
    except Exception as e:
        flash(f'Error processing images: {str(e)}')
        return redirect(url_for('index'))

# Firebase Functions entry point
def drugScreeningApp(request):
    with app.request_context(environ_base=request.environ):
        return app.full_dispatch_request()