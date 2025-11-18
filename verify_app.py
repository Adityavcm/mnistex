import threading
import time
import requests
import numpy as np
from PIL import Image
import io
from app import app

def run_server():
    app.run(port=5001)

def test_prediction():
    # Start server in a separate thread
    thread = threading.Thread(target=run_server)
    thread.daemon = True
    thread.start()
    
    # Give server a moment to start
    time.sleep(2)
    
    print("Creating test image...")
    # Create a dummy image (black background, white digit-ish shape)
    img_data = np.zeros((28, 28), dtype=np.uint8)
    # Draw a simple line (like a 1)
    img_data[5:25, 14] = 255
    
    img = Image.fromarray(img_data)
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    
    print("Sending request to /predict...")
    url = 'http://localhost:5001/predict'
    files = {'file': ('test.png', img_byte_arr, 'image/png')}
    
    try:
        response = requests.post(url, files=files)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200 and 'digit' in response.json():
            print("SUCCESS: Prediction received.")
        else:
            print("FAILURE: Invalid response.")
    except Exception as e:
        print(f"FAILURE: Error making request: {e}")

if __name__ == "__main__":
    test_prediction()
