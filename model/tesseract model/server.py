from flask import Flask, request, jsonify
from flask_cors import CORS
from main import extract_text_and_language
import os

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Global variable to track model connection status
model_connected = False

@app.route("/status", methods=["GET"])
def status():
    global model_connected
    return jsonify({"model_connected": model_connected})

@app.route("/process", methods=["POST"])
def process_image():
    global model_connected
    model_connected = True

    print("/process endpoint hit")  # Log when the endpoint is hit

    if "image" not in request.files:
        print("No image file provided")  # Log if no image is provided
        return jsonify({"status": "error", "message": "No image file provided"})

    image = request.files["image"]
    print(f"Received image: {image.filename}")  # Log the received image filename

    image_path = os.path.join("uploads", image.filename)
    os.makedirs("uploads", exist_ok=True)
    image.save(image_path)

    print(f"Saved image to: {image_path}")  # Log the saved image path

    result = extract_text_and_language(image_path)
    print(f"Processing result: {result}")  # Log the result of processing

    os.remove(image_path)  # Clean up uploaded file
    print(f"Removed image: {image_path}")  # Log the removal of the image

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)