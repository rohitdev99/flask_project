# Flask Project

A Flask application with API endpoint and MongoDB Atlas integration.

## Features

1. **API Endpoint** (`/api`): Returns JSON data from `data.json` file
2. **Form Submission**: Submits data to MongoDB Atlas with proper error handling

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up MongoDB Atlas:
   - Create a MongoDB Atlas account at https://www.mongodb.com/cloud/atlas
   - Create a cluster and get your connection string
   - Copy `.env.example` to `.env` and update with your MongoDB connection details

3. Run the application:
```bash
python app.py
```

4. Access the application:
   - Form page: http://localhost:5000/
   - API endpoint: http://localhost:5000/api

## Project Structure

```
flask_project/
├── app.py                 # Main Flask application
├── data.json              # Backend data file for /api endpoint
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Your environment variables (create from .env.example)
└── templates/
    ├── form.html          # Form page
    └── success.html       # Success page
```

## API Endpoint

- **GET /api**: Returns JSON list from `data.json` file

## Form Submission

- **POST /submit**: Submits form data to MongoDB Atlas
  - On success: Redirects to `/success` page
  - On error: Displays error message on the form page

# flask_project
