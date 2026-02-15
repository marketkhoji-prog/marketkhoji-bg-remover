import runpod
from transformers import pipeline
from PIL import Image
import io
import base64
import requests

# 1. मॉडल को ग्लोबल वेरिएबल में लोड करें (ताकि हर बार लोड न करना पड़े)
# हम 'briaai/RMBG-1.4' का उपयोग कर रहे हैं जो बैकग्राउंड हटाने में सबसे बेहतरीन है।
pipe = pipeline("image-segmentation", model="briaai/RMBG-1.4", trust_remote_code=True)

def download_image(url):
    response = requests.get(url)
    return Image.open(io.BytesIO(response.content))

def base64_to_image(base64_str):
    image_data = base64.b64decode(base64_str)
    return Image.open(io.BytesIO(image_data))

def image_to_base64(image):
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode('utf-8')

# 2. यह मुख्य फंक्शन है जो RunPod चलाएगा
def handler(job):
    job_input = job['input']
    
    # इनपुट चेक करें (URL है या Base64)
    if 'image_url' in job_input:
        image = download_image(job_input['image_url'])
    elif 'image_base64' in job_input:
        image = base64_to_image(job_input['image_base64'])
    else:
        return {"error": "No image_url or image_base64 provided"}

    # 3. बैकग्राउंड हटाएं (High Quality Processing)
    # यह मॉडल ऑटोमैटिकली हाई रेजोल्यूशन को हैंडल करता है
    result_image = pipe(image)
    
    # 4. रिजल्ट को वापस Base64 में बदलें
    output_base64 = image_to_base64(result_image)
    
    return {
        "image_base64": output_base64
    }

# सर्वर स्टार्ट करें
runpod.serverless.start({"handler": handler})