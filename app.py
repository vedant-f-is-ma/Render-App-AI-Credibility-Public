from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configure CORS to allow requests from the specified origin
CORS(app, origins=["https://80693064-6a22-461e-ba93-fec35da33418.lovableproject.com", "https://ai-credible-sources.lovable.app"])

# Initialize OpenAI client with hardcoded API key
try:
    import openai
    openai.api_key = "openai_api_key"
    openai_available = True
    logger.info("OpenAI client initialized successfully")
    # openai_model = "gpt-3.5-turbo"
    openai_model = "o3-2025-04-16"
    openai_max_tokens = 2500
except Exception as e:
    logger.error(f"OpenAI initialization failed: {e}")
    openai_available = False

@app.route("/", methods=["GET"])
def home():
    logger.info("Home endpoint accessed")
    return jsonify({
        "message": "Welcome to the Echo App with OpenAI Integration!",
        "endpoints": {
            "GET /": "This welcome message",
            "POST /echo": "Echo back any JSON data and get OpenAI response using the 'text' field as prompt",
            "GET /health": "Health check endpoint"
        },
        "openai_status": "enabled" if openai_available else "disabled"
    })

@app.route("/echo", methods=["POST"])
def echo():
    try:
        data = request.get_json()
        logger.info(f"Echo endpoint called with data: {json.dumps(data, indent=2)}")
        
        if data is None:
            logger.warning("No JSON data provided in request")
            return jsonify({
                "error": "No JSON data provided",
                "received": "null"
            }), 400
        
        # Extract the 'text' field from the request data
        # text prompt + Also give me the source you used to come up with the information
        # article type 5 paragraphs
        text_prompt = data.get('text')
        text_prompt += " Also give me the source you used to come up with the information. "

        logger.info(f"Extracted text prompt: '{text_prompt}'")
        
        verifySources = data.get('onlyVerifiedSources')
        if verifySources:
            text_prompt += " Verify these sources based on credibility with relevant authors, recent dates, and trustworthy websites. Use those strictly in your response to the prompt and make it more reliable"
        # Call OpenAI API with the text field as prompt
        if openai_available:
            try:
                logger.info(f"Making OpenAI API call with prompt: '{text_prompt}'")
                
                response = openai.ChatCompletion.create(
                    model=openai_model,
                    messages=[
                        {"role": "user", "content": text_prompt}
                    ],
                    max_completion_tokens=openai_max_tokens
                )
                
                openai_response = response.choices[0].message.content
                logger.info(f"OpenAI API call successful. Response: '{openai_response}'")
                logger.info(f"OpenAI usage: {response.usage}")
                
            except Exception as openai_error:
                logger.error(f"OpenAI API error: {str(openai_error)}")
                openai_response = f"OpenAI API error: {str(openai_error)}"
        else:
            logger.warning("OpenAI integration disabled - initialization failed")
            openai_response = "OpenAI integration disabled - initialization failed"
        
        response_data = {
            "message": "Echo successful with OpenAI response",
            "received": data,
            "openai_response": openai_response,
            "timestamp": request.headers.get("X-Request-Time", "unknown")
        }
        
        logger.info(f"Returning response: {json.dumps(response_data, indent=2)}")
        return jsonify(response_data)
        
    except Exception as e:
        logger.error(f"Failed to process request: {str(e)}")
        return jsonify({
            "error": "Failed to process request",
            "details": str(e)
        }), 500

@app.route("/health", methods=["GET"])
def health():
    logger.info("Health endpoint accessed")
    return jsonify({
        "status": "healthy",
        "service": "echo-app-with-openai",
        "openai_status": "enabled" if openai_available else "disabled"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    logger.info(f"Starting Flask app on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)
