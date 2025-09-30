# Backend that uses AI to create an article from credible sources

A simple Flask application that calls openai

## Features

- **GET /**: Welcome message with available endpoints
- **POST /echo**: Echo back any JSON data you send
- **GET /health**: Health check endpoint

## Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. The app will be available at `http://localhost:5000`

## Testing the Echo Endpoint

Send a POST request to `/echo` with JSON data:

```bash
curl -X POST http://localhost:5000/echo \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"Hello, Echo App!\"}"
```

## Deployment on Render

This app is ready to deploy on Render:

1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Set the build command: `pip install -r requirements.txt`
4. Set the start command: `gunicorn app:app`
5. Deploy!

The app will automatically use the PORT environment variable provided by Render.
