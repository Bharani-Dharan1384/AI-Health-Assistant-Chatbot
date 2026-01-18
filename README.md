<<<<<<< HEAD
# AI Health Assistant Chatbot

## Project Overview

The AI Health Assistant Chatbot is a web-based application that provides health advice based on user-inputted symptoms. It uses natural language processing (NLP) and machine learning (ML) techniques to retrieve relevant health FAQs from a knowledge base. The system includes a React frontend for user interaction, a Flask backend for API handling, and MongoDB for storing chat history. The AI module employs Retrieval-Augmented Generation (RAG) principles to match user queries with pre-defined health FAQs.

## Architecture Diagram Description

The application follows a three-tier architecture:

- **Frontend**: React.js application running on the client-side, providing a chat interface for users to input symptoms and view responses.
- **Backend**: Flask API server that receives chat messages, processes them through the AI module, stores interactions in the database, and returns responses.
- **AI Module**: Contains the ML model and FAQ retrieval logic, using TF-IDF vectorization and cosine similarity for matching queries to FAQs.
- **Database**: MongoDB stores chat logs including user messages, AI responses, and timestamps.

Data flow: User → Frontend → Backend API → AI Module (retrieve FAQ) → Backend → Database (store chat) → Frontend (display response).

## How to Run

### Prerequisites
- Python 3.8+
- Node.js 14+
- MongoDB installed and running locally

### Backend and AI Setup
1. Navigate to the `backend` directory:
   ```
   cd backend
   ```
2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Navigate to the `ai_module` directory:
   ```
   cd ../ai_module
   ```
4. Install AI module dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Train the model (optional, as a pre-trained model.pkl may exist):
   ```
   python train_model.py
   ```

### Database Setup
1. Ensure MongoDB is running locally on port 27017.
2. The database `health_assistant` and collection `chats` will be created automatically on first use.

### Running the Backend
1. From the `backend` directory:
   ```
   python app.py
   ```
   The Flask app will run on `http://localhost:5000`.

### Frontend Setup
1. Navigate to the `frontend` directory:
   ```
   cd frontend
   ```
2. Install npm dependencies:
   ```
   npm install
   ```
3. Start the React app:
   ```
   npm start
   ```
   The frontend will run on `http://localhost:3000`.

### Full Application
- Backend: `http://localhost:5000`
- Frontend: `http://localhost:3000`
- Ensure CORS is enabled for cross-origin requests.

## How to Push to GitHub

1. Initialize a Git repository (if not already):
   ```
   git init
   ```
2. Add all files:
   ```
   git add .
   ```
3. Commit changes:
   ```
   git commit -m "Initial commit: AI Health Assistant Chatbot"
   ```
4. Create a new repository on GitHub.
5. Add the remote origin:
   ```
   git remote add origin https://github.com/yourusername/AI-Health-Assistant-Chatbot.git
   ```
6. Push to GitHub:
   ```
   git push -u origin main
   ```

## Disclaimer

This application provides AI-generated health advice based on pre-defined FAQs and is not a substitute for professional medical advice. Always consult a healthcare professional for medical concerns.
=======
# AI-Health-Assistant-Chatbot
CTS NPN – AI Health Assistant Chatbot
>>>>>>> 46af78d0777e49f1c0cc3d115ecddbb93a25e684
