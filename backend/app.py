import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for all routes
CORS(app)

# Safety disclaimer to include in every response
SAFETY_DISCLAIMER = " This is not a medical diagnosis. Please consult a doctor."

# Try to import AI module and DB, but handle gracefully if they fail
AI_MODULE_AVAILABLE = False
get_safe_response = None

try:
    from ai_module.predict import get_safe_response
    AI_MODULE_AVAILABLE = True
    print("✓ AI module loaded successfully")
except Exception as e:
    print(f"⚠ Warning: AI module not available: {e}")
    print("⚠ Continuing with fallback response system")

try:
    from db import chats_collection
    DB_AVAILABLE = True
    print("✓ Database connection available")
except Exception as e:
    print(f"⚠ Warning: Database not available: {e}")
    DB_AVAILABLE = False
    chats_collection = None

def get_fallback_response(user_message):
    """
    Ultimate fallback response generator when AI module is unavailable.
    Returns a safe reply string.
    """
    if not user_message:
        user_message = ""
    
    user_lower = str(user_message).lower()
    
    # Simple keyword-based fallback
    if any(word in user_lower for word in ['fever', 'temperature', 'hot']):
        return f"Fever often indicates an infection. Rest, stay hydrated, and monitor your temperature. If it persists or is very high, see a doctor.{SAFETY_DISCLAIMER}"
    elif any(word in user_lower for word in ['headache', 'head pain']):
        return f"Headaches can have various causes. Rest, stay hydrated, and avoid triggers. If severe or persistent, consult a doctor.{SAFETY_DISCLAIMER}"
    elif any(word in user_lower for word in ['chest pain', 'heart']):
        return f"⚠️ Chest pain can be serious. Please seek immediate medical attention if it's severe or accompanied by other symptoms.{SAFETY_DISCLAIMER}"
    elif any(word in user_lower for word in ['sore throat', 'throat']):
        return f"For a sore throat, try warm liquids, salt water gargle, and rest. If it persists, see a doctor.{SAFETY_DISCLAIMER}"
    elif any(word in user_lower for word in ['cough', 'coughing']):
        return f"Coughing helps clear airways. Stay hydrated and rest. If cough persists or is severe, consult a healthcare provider.{SAFETY_DISCLAIMER}"
    elif any(word in user_lower for word in ['tired', 'fatigue', 'sleep']):
        return f"Fatigue can have many causes. Ensure adequate rest, hydration, and nutrition. If persistent, consider consulting a healthcare provider.{SAFETY_DISCLAIMER}"
    else:
        return f"I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional.{SAFETY_DISCLAIMER}"

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle POST requests to /chat endpoint.
    ALWAYS returns JSON with 'reply' field containing a string response.
    NEVER throws errors to frontend.
    """
    # Ultimate safety wrapper - catch ALL exceptions
    try:
        # Get JSON data from request
        data = None
        try:
            data = request.get_json()
        except Exception as e:
            print(f"Error parsing JSON: {e}")
            # Return default response for invalid JSON
            return jsonify({
                'reply': f"I'm here to help with health-related questions. Please send a valid message.{SAFETY_DISCLAIMER}"
            })
        
        # Extract user message
        user_message = ""
        if data and isinstance(data, dict) and 'message' in data:
            user_message = data.get('message', '')
        elif data and isinstance(data, dict) and 'text' in data:
            user_message = data.get('text', '')
        else:
            # No message field found, return helpful response
            return jsonify({
                'reply': f"I'm here to help with health-related questions. Please describe your symptoms or ask a health question.{SAFETY_DISCLAIMER}"
            })
        
        # Normalize user message
        if not isinstance(user_message, str):
            user_message = str(user_message)
        user_message = user_message.strip()
        
        # Get AI response using multi-layer system
        ai_reply = None
        
        if AI_MODULE_AVAILABLE and get_safe_response:
            try:
                # Use the robust get_safe_response function
                ai_reply = get_safe_response(user_message)
                # Ensure safety disclaimer is included
                if SAFETY_DISCLAIMER not in ai_reply:
                    ai_reply += SAFETY_DISCLAIMER
            except Exception as e:
                print(f"Error calling get_safe_response: {e}")
                ai_reply = None
        
        # Use fallback if AI failed
        if not ai_reply:
            try:
                ai_reply = get_fallback_response(user_message)
            except Exception as e:
                print(f"Error in fallback response: {e}")
                # Ultimate fallback
                ai_reply = f"I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional.{SAFETY_DISCLAIMER}"
        
        # Ensure reply is a string and not empty
        if not ai_reply or not isinstance(ai_reply, str):
            ai_reply = f"I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional.{SAFETY_DISCLAIMER}"
        
        # Ensure safety disclaimer is always present
        if SAFETY_DISCLAIMER not in ai_reply:
            ai_reply += SAFETY_DISCLAIMER
        
        # Store the chat in MongoDB (optional, don't fail if DB is unavailable)
        if DB_AVAILABLE and chats_collection:
            try:
                chat_document = {
                    'user_message': user_message,
                    'ai_response': ai_reply,
                    'timestamp': datetime.utcnow()
                }
                chats_collection.insert_one(chat_document)
            except Exception as e:
                print(f"Warning: Could not save to database: {e}")
                # Continue even if DB save fails
        
        # ALWAYS return JSON response in consistent format
        return jsonify({
            'reply': ai_reply
        })
    
    except Exception as e:
        # Catch-all error handler - ALWAYS return a valid response
        print(f"Unexpected error in /chat endpoint: {e}")
        import traceback
        traceback.print_exc()
        
        # Return a safe default response
        return jsonify({
            'reply': f"I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional.{SAFETY_DISCLAIMER}"
        })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint to verify the API is running."""
    return jsonify({
        'status': 'healthy',
        'ai_module_available': AI_MODULE_AVAILABLE,
        'database_available': DB_AVAILABLE
    })

if __name__ == '__main__':
    # Run the Flask app in debug mode on port 5000
    print("=" * 60)
    print("Starting Health Assistant API server...")
    print(f"AI Module Available: {AI_MODULE_AVAILABLE}")
    print(f"Database Available: {DB_AVAILABLE}")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)