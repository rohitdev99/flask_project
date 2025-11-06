from flask import Flask, render_template, request, redirect, url_for, jsonify
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# MongoDB Atlas connection
MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb+srv://username:password@cluster.mongodb.net/dbname?retryWrites=true&w=majority')
DB_NAME = os.getenv('DB_NAME', 'flask_db')
COLLECTION_NAME = os.getenv('COLLECTION_NAME', 'submissions')

# Data file path
DATA_FILE = 'data.json'

def get_mongo_client():
    """Create and return MongoDB client"""
    try:
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        # Test connection
        client.admin.command('ping')
        return client
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        return None

@app.route('/')
def index():
    """Render the form page"""
    return render_template('form.html')

@app.route('/api', methods=['GET'])
def api():
    """Return JSON list from backend file"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return jsonify(data)
        else:
            # Return empty list if file doesn't exist
            return jsonify([])
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON in data file'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/submit', methods=['POST'])
def submit():
    """Handle form submission to MongoDB Atlas"""
    try:
        # Get form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        
        # Basic validation
        if not name or not email:
            return render_template('form.html', 
                                 error='Name and email are required fields.')
        
        # Connect to MongoDB
        client = get_mongo_client()
        if client is None:
            return render_template('form.html', 
                                 error='Failed to connect to MongoDB. Please check your connection string.')
        
        # Insert data into MongoDB
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]
        
        document = {
            'name': name,
            'email': email,
            'message': message
        }
        
        result = collection.insert_one(document)
        
        # Close connection
        client.close()
        
        # Redirect to success page
        return redirect(url_for('success'))
        
    except Exception as e:
        # Display error on the same page
        return render_template('form.html', error=f'Error submitting data: {str(e)}')

@app.route('/success')
def success():
    """Display success message"""
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)

