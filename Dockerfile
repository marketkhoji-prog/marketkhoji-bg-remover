# बेस इमेज (PyTorch पहले से इंस्टॉल है)
FROM pytorch/pytorch:2.2.0-cuda12.1-cudnn8-runtime

# वर्किंग डायरेक्टरी सेट करें
WORKDIR /app

# रिक्वायरमेंट फाइल कॉपी करें और इंस्टॉल करें
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# हमारा कोड कॉपी करें
COPY handler.py .

# कमांड चलाएं
CMD [ "python", "-u", "handler.py" ]