from flask import Flask, render_template, request, redirect, url_for, session, flash
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this to a secure random key

# Load CNN Model
model = load_model('CNN_model.h5')

# Ensure the uploads folder exists
UPLOAD_FOLDER = 'static/uploads/'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Class labels and suggestions
class_labels = {0: 'Cheetah', 1: 'Deer', 2: 'Elephant', 3: 'Lion', 4: 'Tiger'}
suggestions = {
    'Cheetah':  "Scientific Name:  Acinonyx jubatus;  Weight (kg)males: 50-72  Females: 30-50;  Shoulder Height (m): 0.7–0.9;  Lifespan (years): 10–12;  Top Speed (km/h): 80-90;  Habitat: Open savannas and grasslands;  IUCN Status: Vulnerable.",
    'Deer':  "Scientific Name: Odocoileus virginianus;  Weight (kg): bucks: 68-136  Does: 45-68;  Shoulder Height (m)~0.7–0.9;  Lifespan (years): 6–14 (wild) sometimes longer in captivity;  Top Speed (km/h): ~48;  Habitat: Woodlands, fields, and suburban regions;	 IUCN StatusLeast: Concern.",
    'Elephant':  "Scientific Name: Loxodonta;  yWeight (kg): males: 4,500-6,800  Females: 2,700-3,600;  Shoulder Height (m): 3–4;  Lifespan (years): 60–70; Top Speed (km/h): ~40;	Habitat: Savannahs, forests, and riverine areas:  IUCN Status: Endangered.",
    'Lion':  "Scientific Name: Panthera leo;  Weight (kg): males: 150-250  Females: 120-182;  Shoulder Height (m): ~1.2;  Lifespan (years): 10–14 (wild) up to 20 (captivity);  Top Speed (km/h): ~80 (short bursts);  Habitat: Open savannas & grasslands;  IUCN Status: Vulnerable.",
    'Tiger':  "Scientific Name: Panthera tigris;  Weight (kg): males: 180-306  Females: 100-160;  Shoulder Height (m): 0.9–1.1;  Lifespan (years):10–15 (wild) up to 20 (captivity);  Top Speed (km/h):~65;  Habitat: Forests, grasslands, and mangrove areas;  IUCN Status: Endangered."
}

# Sample login credentials
USER_CREDENTIALS = {"admin": "1234"}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
            session['user'] = username
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials. Please try again.', 'danger')

    return render_template('login.html')

@app.route('/home', methods=['GET', 'POST'])
def index():
    if 'user' not in session:
        return redirect(url_for('login'))

    predicted_class = None
    suggestion = None
    image_path = None

    if request.method == 'POST':
        file = request.files.get('file')

        if not file or file.filename == '':
            flash('No file selected!', 'danger')
            return redirect(request.url)

        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Load and preprocess the image
        img = image.load_img(filepath, target_size=(224, 224))
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        # Predict
        predictions = model.predict(img_array)
        predicted_class_index = np.argmax(predictions)
        predicted_class = class_labels[predicted_class_index]
        suggestion = suggestions[predicted_class]

        # Pass the image path to the template
        image_path = filepath

    return render_template('index.html', prediction=predicted_class, suggestion=suggestion, image_path=image_path)

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
