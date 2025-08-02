# app.py

import os
import smtplib
from email.mime.text import MIMEText
from flask import Flask, request, jsonify
from flask_cors import CORS

# Initialize the Flask application
app = Flask(__name__)

# Configure CORS to allow requests from your GitHub Pages URL.
CORS(app, origins="https://pgxprogramming.github.io/Portfolio/")

# Load environment variables for email credentials
# You will set these in the Render dashboard
SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_PASSWORD = os.getenv('SENDER_PASSWORD')
RECEIVER_EMAIL = os.getenv('RECEIVER_EMAIL')

if not all([SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL]):
    print("Warning: Email credentials not found in environment variables. Email sending will fail.")

@app.route('/')
def home():
    """
    A simple home route to confirm the server is running.
    This page is not used by your GitHub Pages form, but is good for debugging.
    """
    return "The Flask server is running and ready to receive form submissions!"

@app.route('/send_email', methods=['POST'])
def send_email():
    """
    Handles POST requests from the contact form.
    It extracts the form data and sends an email.
    """
    try:
        # Extract form data from the incoming request
        name = request.json.get('name')
        email = request.json.get('email')
        message = request.json.get('message')

        # Basic validation
        if not name or not email or not message:
            return jsonify({"error": "Missing form data."}), 400

        # Construct the email body
        email_body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"

        # Create the email message object
        msg = MIMEText(email_body)
        msg['Subject'] = 'New Contact Form Submission'
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECEIVER_EMAIL

        # Use an SMTP server to send the email
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        
        # Return a success message
        return jsonify({"message": "Email sent successfully!"}), 200

    except Exception as e:
        # Handle any exceptions that occur during the process
        print(f"An error occurred: {e}")
        return jsonify({"error": "Failed to send email."}), 500

if __name__ == '__main__':
    # When deploying to Render, the 'PORT' environment variable is used
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
