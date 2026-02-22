import os
import pickle
import numpy as np
import pandas as pd
from dotenv import load_dotenv
import flask
from flask import Flask, render_template, request, jsonify

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('APP_SECRET_KEY', 'default_secret_key')

# Configuration from env
PORT = int(os.environ.get('PORT', 8080))
DEBUG = os.environ.get('FLASK_ENV') == 'development'

# Load the model and encoders
try:
    with open('model.pkl', 'rb') as f:
        data = pickle.load(f)
        model = data['model']
        le_sex = data['le_sex']
        le_embarked = data['le_embarked']
        feature_names = data['feature_names']
except FileNotFoundError:
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not trained yet.'}), 500
    
    try:
        # Get data from form
        pclass = int(request.form['pclass'])
        sex = request.form['sex']
        age = float(request.form['age'])
        sibsp = int(request.form['sibsp'])
        parch = int(request.form['parch'])
        fare = float(request.form['fare'])
        embarked = request.form['embarked']
        
        # Preprocess inputs
        sex_encoded = le_sex.transform([sex])[0]
        embarked_encoded = le_embarked.transform([embarked])[0]
        
        # Create input array
        features = np.array([[pclass, sex_encoded, age, sibsp, parch, fare, embarked_encoded]])
        
        # Prediction
        prediction = model.predict(features)[0]
        prediction_proba = model.predict_proba(features)[0][1]
        
        result = "Survived" if prediction == 1 else "Did Not Survive"
        prob_text = f"{prediction_proba * 100:.2f}% survival probability"
        
        return jsonify({
            'prediction': result,
            'probability': prob_text,
            'prediction_class': int(prediction)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=DEBUG, port=PORT, host='0.0.0.0')
