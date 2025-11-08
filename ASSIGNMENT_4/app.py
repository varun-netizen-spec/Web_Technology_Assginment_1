from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# Function to validate email
def is_valid_email(email):
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(email_regex, email)

# Function to validate mobile number (simple validation)
def is_valid_mobile(mobile):
    return len(mobile) == 10 and mobile.isdigit()

# Route for user registration
@app.route('/register', methods=['POST'])
def register():
    data = request.json

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    mobile = data.get('mobile')

    # Validate name
    if not name or len(name) < 3:
        return jsonify({"error": "Name must be at least 3 characters long."}), 400

    # Validate email
    if not email or not is_valid_email(email):
        return jsonify({"error": "Invalid email address."}), 400

    # Validate password (minimum 6 characters)
    if not password or len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters long."}), 400

    # Validate mobile number
    if not mobile or not is_valid_mobile(mobile):
        return jsonify({"error": "Invalid mobile number. It should be 10 digits."}), 400

    # If all validations pass
    return jsonify({"message": "Registration successful!"}), 200

if __name__ == '__main__':
    app.run(debug=True)
