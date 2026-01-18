import pickle
import json
import os
import re
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

# Global variables for loaded resources
model = None
vectorizer = None
faqs = None
faq_vectorizer = None
question_vectors = None

# Comprehensive keyword-based medical intent detection
MEDICAL_KEYWORDS = {
    'fever': {
        'keywords': ['fever', 'temperature', 'hot', 'burning', 'chills', 'shivering', 'high temp'],
        'advice': 'Fever is usually a sign that your body is fighting an infection. Rest, stay hydrated, drink plenty of fluids, and monitor your temperature. If fever persists above 102°F (39°C) or lasts more than 3 days, consult a healthcare provider.'
    },
    'headache': {
        'keywords': ['headache', 'head pain', 'migraine', 'head ache', 'head hurting', 'pain in head'],
        'advice': 'Headaches can be caused by various factors including stress, dehydration, lack of sleep, or underlying conditions. Rest in a dark, quiet room, stay hydrated, and consider over-the-counter pain relief if appropriate. If headaches are severe, frequent, or persistent, consult a doctor.'
    },
    'cough': {
        'keywords': ['cough', 'coughing', 'hacking', 'dry cough', 'wet cough'],
        'advice': 'Coughing helps clear your airways. Stay hydrated, use a humidifier, and avoid irritants like smoke. If cough persists for more than a week, is accompanied by fever, or produces blood, see a healthcare provider.'
    },
    'cold': {
        'keywords': ['cold', 'runny nose', 'stuffy nose', 'nasal congestion', 'sneezing'],
        'advice': 'Common cold symptoms usually resolve within 7-10 days. Rest, stay hydrated, use saline nasal sprays, and get plenty of sleep. If symptoms worsen or persist, consult a healthcare provider.'
    },
    'pain': {
        'keywords': ['pain', 'hurting', 'ache', 'sore', 'discomfort'],
        'advice': 'Pain can have many causes. Rest the affected area, apply ice or heat as appropriate, and consider over-the-counter pain relief. If pain is severe, persistent, or interferes with daily activities, please consult a healthcare provider.'
    },
    'stomach': {
        'keywords': ['stomach', 'stomachache', 'stomach pain', 'abdominal', 'belly', 'nausea', 'vomiting'],
        'advice': 'Stomach issues can be caused by various factors. Stay hydrated, eat light and bland foods, and avoid spicy or fatty foods. If symptoms are severe, persistent, or include blood, seek medical attention.'
    },
    'sleep': {
        'keywords': ['sleep', 'insomnia', 'tired', 'fatigue', 'exhausted', 'can\'t sleep', 'sleepless'],
        'advice': 'Good sleep is essential for health. Maintain a regular sleep schedule, create a comfortable sleep environment, avoid screens before bed, and limit caffeine. If sleep problems persist, consider consulting a healthcare provider.'
    },
    'stress': {
        'keywords': ['stress', 'stressed', 'anxiety', 'worried', 'nervous', 'overwhelmed'],
        'advice': 'Managing stress is important for overall health. Practice deep breathing, exercise regularly, maintain a healthy routine, and consider talking to someone. If stress becomes overwhelming, consider speaking with a mental health professional.'
    },
    'chest_pain': {
        'keywords': ['chest pain', 'chest discomfort', 'heart pain', 'chest tightness'],
        'advice': '⚠️ IMPORTANT: Chest pain can be serious and requires immediate medical attention. If you experience severe chest pain, especially with shortness of breath, dizziness, or radiating pain, seek emergency medical care immediately.'
    },
    'dizziness': {
        'keywords': ['dizzy', 'dizziness', 'lightheaded', 'vertigo', 'feeling faint'],
        'advice': 'Dizziness can be caused by various factors including low blood pressure, dehydration, or inner ear issues. Move slowly, stay hydrated, and sit or lie down if needed. If dizziness is severe or persistent, consult a healthcare provider.'
    },
    'sore_throat': {
        'keywords': ['sore throat', 'throat pain', 'throat hurt', 'swollen throat', 'throat sore'],
        'advice': 'For a sore throat, try warm liquids, salt water gargle, throat lozenges, and rest your voice. If it persists more than a few days or is severe, see a healthcare provider.'
    }
}

# Generic fallback responses for when nothing matches
GENERIC_FALLBACKS = [
    "I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional.",
    "Thank you for sharing. It's important to listen to your body and take care of yourself. Rest, stay hydrated, and monitor how you feel. If you have ongoing concerns, consider speaking with a healthcare provider.",
    "I appreciate you reaching out. General health maintenance includes adequate rest, proper hydration, balanced nutrition, and regular exercise. If you have specific health concerns, please consult with a healthcare professional.",
    "Your health is important. Make sure to get enough rest, stay hydrated, eat nutritious meals, and pay attention to your body's signals. If symptoms persist or cause concern, please seek professional medical advice."
]

def load_resources():
    """Load model, vectorizer, and FAQs safely with error handling."""
    global model, vectorizer, faqs, faq_vectorizer, question_vectors
    
    try:
        # Load the trained model and vectorizer
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        if os.path.exists(model_path):
            with open(model_path, 'rb') as f:
                model, vectorizer = pickle.load(f)
    except Exception as e:
        print(f"Warning: Could not load model: {e}")
        model = None
        vectorizer = None
    
    try:
        # Load FAQs from JSON
        faqs_path = os.path.join(os.path.dirname(__file__), 'health_faqs.json')
        with open(faqs_path, 'r', encoding='utf-8') as f:
            faqs = json.load(f)
        
        # Pre-compute FAQ vectors for better performance
        if faqs:
            questions = list(faqs.keys())
            faq_vectorizer = TfidfVectorizer(stop_words='english')
            question_vectors = faq_vectorizer.fit_transform(questions)
        else:
            faq_vectorizer = None
            question_vectors = None
    except Exception as e:
        print(f"Warning: Could not load FAQs: {e}")
        faqs = {}
        faq_vectorizer = None
        question_vectors = None

# Load resources at module import
load_resources()

def keyword_based_intent_detection(user_message):
    """
    LAYER 1: Keyword-based medical intent detection.
    Returns advice string if keyword match found, None otherwise.
    """
    if not user_message:
        return None
    
    user_lower = user_message.lower()
    best_match = None
    best_score = 0
    
    # Check each medical keyword category
    for category, data in MEDICAL_KEYWORDS.items():
        score = sum(1 for keyword in data['keywords'] if keyword in user_lower)
        if score > best_score:
            best_score = score
            best_match = data['advice']
    
    # Return advice if we found a match
    if best_match and best_score > 0:
        return best_match
    
    return None

def ml_prediction_with_confidence(user_message):
    """
    LAYER 2: ML prediction (only if model is available and confidence is acceptable).
    Returns prediction result if available, None otherwise.
    """
    if not model or not vectorizer:
        return None
    
    try:
        # Preprocess input
        X_input = vectorizer.transform([user_message])
        # Get prediction
        prediction = model.predict(X_input)[0]
        # Get prediction probability for confidence
        probabilities = model.predict_proba(X_input)[0]
        confidence = max(probabilities)
        
        # Only use ML prediction if confidence is above threshold
        if confidence > 0.6:  # 60% confidence threshold
            return {
                'prediction': prediction,
                'confidence': confidence,
                'is_serious': prediction == 1
            }
    except Exception as e:
        print(f"ML prediction error: {e}")
    
    return None

def rag_faq_lookup(user_message):
    """
    LAYER 3: RAG / FAQ lookup.
    Returns FAQ answer string if found, None otherwise.
    """
    if not faqs or not faq_vectorizer or question_vectors is None:
        return None
    
    try:
        # Vectorize the input
        input_vector = faq_vectorizer.transform([user_message])
        # Compute cosine similarities
        similarities = cosine_similarity(input_vector, question_vectors).flatten()
        # Find the index of the most similar question
        best_index = similarities.argmax()
        best_similarity = similarities[best_index]
        
        # Only return if similarity is above threshold
        if best_similarity > 0.3:  # 30% similarity threshold
            questions = list(faqs.keys())
            best_question = questions[best_index]
            return faqs[best_question]
    except Exception as e:
        print(f"FAQ lookup error: {e}")
    
    return None

def get_generic_fallback(user_message):
    """
    LAYER 4: Generic fallback response.
    ALWAYS returns a safe, calm response string.
    """
    import hashlib
    # Use message hash to consistently select a fallback
    if user_message:
        hash_val = int(hashlib.md5(user_message.encode()).hexdigest(), 16)
        index = hash_val % len(GENERIC_FALLBACKS)
        return GENERIC_FALLBACKS[index]
    return GENERIC_FALLBACKS[0]

def get_safe_response(user_message):
    """
    MAIN FUNCTION: Multi-layer response system that ALWAYS returns a reply string.
    Follows the exact pipeline order specified.
    
    Returns: string (always, never fails)
    """
    # Safety wrapper - catch ALL exceptions
    try:
        # Validate input
        if not user_message:
            user_message = ""
        if not isinstance(user_message, str):
            user_message = str(user_message)
        
        user_message = user_message.strip()
        
        # If empty, return a helpful message
        if not user_message:
            return "I'm here to help with health-related questions. Please describe your symptoms or ask a health question, and I'll do my best to provide general guidance."
        
        response_parts = []
        found_match = False
        
        # LAYER 1: Keyword-based medical intent detection
        keyword_advice = None
        try:
            keyword_advice = keyword_based_intent_detection(user_message)
            if keyword_advice:
                response_parts.append(keyword_advice)
                found_match = True
        except Exception as e:
            print(f"Keyword detection error: {e}")
        
        # LAYER 2: ML prediction (only if we found a keyword match - for seriousness check)
        if found_match:
            try:
                ml_result = ml_prediction_with_confidence(user_message)
                if ml_result and ml_result['is_serious']:
                    # Add serious symptom warning only if not already present
                    if not any('IMPORTANT' in part or 'urgent' in part.lower() or 'immediate' in part.lower() for part in response_parts):
                        response_parts.append("Given the nature of your symptoms, please consider consulting a healthcare professional soon.")
            except Exception as e:
                print(f"ML prediction error: {e}")
        
        # LAYER 3: RAG / FAQ lookup (only if no keyword match yet)
        if not found_match:
            faq_answer = None
            try:
                faq_answer = rag_faq_lookup(user_message)
                if faq_answer:
                    response_parts.append(faq_answer)
                    found_match = True
            except Exception as e:
                print(f"FAQ lookup error: {e}")
        
        # LAYER 4: Generic fallback if nothing found
        if not found_match or not response_parts:
            try:
                fallback = get_generic_fallback(user_message)
                # Replace with fallback if we have no matches, or append if we have partial matches
                if not found_match:
                    response_parts = [fallback]
                elif not response_parts:
                    response_parts.append(fallback)
            except Exception as e:
                print(f"Fallback error: {e}")
                # Ultimate fallback
                response_parts = ["I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional."]
        
        # Combine all response parts
        final_response = " ".join(response_parts)
        
        # Ensure response is not empty (safety check)
        if not final_response or len(final_response.strip()) < 10:
            final_response = get_generic_fallback(user_message)
        
        return final_response
        
    except Exception as e:
        # Ultimate safety net - return a safe response even if everything fails
        print(f"Critical error in get_safe_response: {e}")
        return "I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional."

def predict(user_message):
    """
    Legacy function for backward compatibility.
    Returns dict with format: {"condition": "...", "advice": "..."}
    """
    try:
        reply = get_safe_response(user_message)
        # Extract condition from reply if possible
        condition = "General Health Concern"
        if any(keyword in user_message.lower() for keyword in ['fever', 'temperature']):
            condition = "Fever"
        elif any(keyword in user_message.lower() for keyword in ['headache', 'head pain']):
            condition = "Headache"
        elif any(keyword in user_message.lower() for keyword in ['cough']):
            condition = "Cough"
        elif any(keyword in user_message.lower() for keyword in ['chest pain']):
            condition = "Chest Pain"
        
        return {
            "condition": condition,
            "advice": reply
        }
    except Exception as e:
        print(f"Error in predict: {e}")
        return {
            "condition": "General Health Concern",
            "advice": get_safe_response(user_message)
        }

# Example usage
if __name__ == "__main__":
    test_inputs = [
        "i have headache daily",
        "i feel tired",
        "random text",
        "help me",
        "i have fever from morning"
    ]
    
    for test_input in test_inputs:
        result = get_safe_response(test_input)
        print(f"\nInput: {test_input}")
        print(f"Response: {result}")
        print("-" * 50)