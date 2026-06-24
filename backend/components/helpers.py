import base64
import os
import json
from datetime import datetime


def encode_image(image_path):
    if not image_path or not os.path.exists(image_path):
        return None
    with open(image_path, "rb") as image_file:
        return "data:image/png;base64," + base64.b64encode(image_file.read()).decode()


def save_report(data, filename=None):
    os.makedirs('reports', exist_ok=True)
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"report_{timestamp}.json"
    filepath = os.path.join('reports', filename)

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

    return filepath