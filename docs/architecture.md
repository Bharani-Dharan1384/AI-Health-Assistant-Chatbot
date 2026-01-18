# Architecture

## System Components

The AI Health Assistant Chatbot is structured as a three-tier web application with the following main components:

### 1. Frontend (React.js)
- **Purpose**: Provides the user interface for interacting with the chatbot.
- **Key Features**:
  - Chat interface for inputting symptoms and displaying responses.
  - Sends POST requests to the backend API.
  - Displays AI-generated responses with disclaimers.
- **Technologies**: React, JavaScript, HTML, CSS.

### 2. Backend (Flask)
- **Purpose**: Handles API requests, integrates with the AI module, and manages data storage.
- **Key Features**:
  - `/chat` endpoint for receiving user messages.
  - Processes messages through the AI module to retrieve relevant FAQs.
  - Stores chat history in MongoDB.
  - Returns JSON responses with AI advice and disclaimers.
- **Technologies**: Flask, Python, Flask-CORS.

### 3. AI Module
- **Purpose**: Contains the machine learning and NLP logic for processing user queries.
- **Key Features**:
  - Loads pre-trained models and FAQ data.
  - Uses TF-IDF vectorization and cosine similarity for retrieval.
  - Matches user symptoms to the most relevant FAQ answers.
- **Technologies**: scikit-learn, NLTK, pickle, JSON.

### 4. Database (MongoDB)
- **Purpose**: Persists chat interactions for logging and potential future analysis.
- **Key Features**:
  - Stores user messages, AI responses, and timestamps.
  - Uses a document-based structure for flexible data storage.
- **Technologies**: MongoDB, PyMongo.

## Data Flow

1. **User Input**: User enters symptoms in the React frontend.
2. **API Request**: Frontend sends a POST request to `/chat` endpoint with the message.
3. **AI Processing**: Backend calls the AI module's `retrieve_relevant_faq` function.
4. **FAQ Retrieval**: AI module vectorizes the input, computes similarities with FAQ questions, and returns the best matching answer.
5. **Response Generation**: Backend appends a disclaimer and prepares the JSON response.
6. **Data Storage**: Chat interaction is inserted into MongoDB.
7. **User Response**: Frontend receives and displays the AI response.

## Architecture Diagram

```
[User Browser]
     |
     | HTTP POST /chat
     v
[React Frontend] <--> [Flask Backend]
                        |
                        | AI Processing
                        v
                   [AI Module]
                   (TF-IDF + Cosine Similarity)
                        |
                        | FAQ Retrieval
                        v
                   [Health FAQs JSON]
                        |
                        | Data Storage
                        v
                   [MongoDB]
```

This architecture ensures separation of concerns, scalability, and maintainability while providing a responsive user experience.