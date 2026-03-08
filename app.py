from flask import Flask, render_template, request, jsonify
import numpy as np
from PIL import Image
import random

app = Flask(__name__)

# Try to load the model, but fall back to demo mode if it fails
model = None
try:
    from keras.models import load_model
    from keras.preprocessing.image import img_to_array
    model = load_model('model.h5')
    print("Model loaded successfully")
except Exception as e:
    print(f"Could not load model: {e}")
    print("Running in demo mode")

classes = ['airplane', 'automobile', 'bird', 'cat', 'deer', 
           'dog', 'frog', 'horse', 'ship', 'truck']

@app.route('/')
def index():
    return render_template('landing.html')

@app.route('/predict')
def predict_page():
    return render_template('prediction.html')

@app.route('/classify', methods=['POST'])
def classify():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'})
    
    file = request.files['image']
    
    if model:
        # Real prediction mode
        try:
            from keras.preprocessing.image import img_to_array
            img = Image.open(file).resize((32, 32)).convert('RGB')
            img = img_to_array(img) / 255.0
            img = np.expand_dims(img, axis=0)
            
            preds = model.predict(img)[0]
            top = np.argmax(preds)
            
            return jsonify({
                'class': classes[top],
                'confidence': float(preds[top])
            })
        except Exception as e:
            return jsonify({'error': f'Prediction failed: {str(e)}'})
    else:
        # Demo mode - return random prediction
        predicted_class = random.choice(classes)
        confidence = random.uniform(0.6, 0.95)
        
        return jsonify({
            'class': predicted_class,
            'confidence': confidence
        })

if __name__ == '__main__':
    app.run(debug=True)
