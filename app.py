import os
import numpy as np
import tensorflow as tf
from flask import Flask, request, render_template, jsonify
from PIL import Image
import io
import base64

app = Flask(__name__)

# Load the trained model
MODEL_PATH = 'mnist_mlp_model.h5'
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print(f"Model loaded from {MODEL_PATH}")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

def preprocess_image(image_bytes):
    """
    Preprocess the uploaded image to match the model's input shape.
    The model expects (1, 784) input, normalized to [0, 1].
    """
    try:
        # Open image using PIL
        img = Image.open(io.BytesIO(image_bytes))
        
        # Convert to grayscale
        img = img.convert('L')
        
        # Resize to 28x28
        img = img.resize((28, 28))
        
        # Convert to numpy array
        img_array = np.array(img)
        
        # Invert colors if necessary (MNIST is white on black, but usually users upload black on white)
        # Simple heuristic: if average pixel value is high (>127), assume white background and invert
        if np.mean(img_array) > 127:
            img_array = 255 - img_array
            
        # Normalize to [0, 1]
        img_array = img_array.astype('float32') / 255.0
        
        # Flatten to (1, 784)
        img_array = img_array.reshape(1, 784)
        
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None

def parse_hex_image(hex_content):
    """
    Parse a hex file content into a numpy array.
    Expected format: 784 lines, each with a 2-digit hex string.
    """
    try:
        lines = hex_content.strip().splitlines()
        if len(lines) != 784:
            print(f"Warning: Hex file has {len(lines)} lines, expected 784.")
            # Try to proceed if it's close or just warn? For now, strict check or just take first 784?
            # Let's be strict but allow some whitespace issues
            lines = [l for l in lines if l.strip()]
            if len(lines) != 784:
                 # Fallback for some formats that might have header/footer? 
                 # The user's file seemed to have exactly 784 lines of data based on get_mnist_image.py
                 pass

        pixel_values = []
        for line in lines:
            # Decode hex string to integer
            line = line.strip()
            if not line: continue
            val = int(line, 16)
            pixel_values.append(val)
        
        if len(pixel_values) != 784:
             raise ValueError(f"Expected 784 pixel values, got {len(pixel_values)}")

        img_array = np.array(pixel_values, dtype=np.uint8)
        img_array = img_array.reshape(1, 784)
        
        # Normalize to [0, 1]
        img_array = img_array.astype('float32') / 255.0
        
        return img_array
    except Exception as e:
        print(f"Error parsing hex image: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and model:
        try:
            is_hex_file = file.filename.lower().endswith('.hex')
            
            # Check file extension
            if is_hex_file:
                # Read as text
                content = file.read().decode('utf-8')
                processed_img = parse_hex_image(content)
                
                # Create a displayable image from hex data
                # Parse hex again to get pixel values for visualization
                lines = content.strip().splitlines()
                pixel_values = []
                for line in lines:
                    line = line.strip()
                    if not line: continue
                    val = int(line, 16)
                    pixel_values.append(val)
                
                # Create 28x28 image
                img_array = np.array(pixel_values[:784], dtype=np.uint8).reshape(28, 28)
                img_pil = Image.fromarray(img_array, mode='L')
                
                # Convert to base64 for display
                buffered = io.BytesIO()
                img_pil.save(buffered, format="PNG")
                img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
                image_data_url = f"data:image/png;base64,{img_base64}"
            else:
                # Assume image
                img_bytes = file.read()
                processed_img = preprocess_image(img_bytes)
                image_data_url = None  # For regular images, frontend already has the data
            
            if processed_img is not None:
                # Predict
                prediction = model.predict(processed_img)
                predicted_digit = int(np.argmax(prediction))
                confidence = float(np.max(prediction))
                
                response_data = {
                    'digit': predicted_digit,
                    'confidence': f"{confidence:.2%}"
                }
                
                # Add image data for hex files
                if is_hex_file and image_data_url:
                    response_data['image_data'] = image_data_url
                
                return jsonify(response_data)
            else:
                return jsonify({'error': 'Failed to process image'}), 500
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500

    return jsonify({'error': 'Unknown error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
