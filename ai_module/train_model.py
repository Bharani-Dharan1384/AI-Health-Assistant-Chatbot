import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
import pickle

# Download necessary NLTK data for tokenization (if not already downloaded)
nltk.download('punkt')

# Sample symptom data: list of tuples (symptom_text, label)
# Label 0: Normal symptom, Label 1: Serious symptom
sample_data = [
    ("I have a mild headache", 0),
    ("Feeling a bit tired", 0),
    ("Severe chest pain and shortness of breath", 1),
    ("High fever and chills", 1),
    ("Slight cough and runny nose", 0),
    ("Dizziness and nausea", 1),
    ("Back pain after exercise", 0),
    ("Persistent vomiting and abdominal pain", 1),
    ("Sore throat", 0),
    ("Unconsciousness and confusion", 1)
]

# Separate texts and labels
texts = [text for text, label in sample_data]
labels = [label for text, label in sample_data]

# Preprocessing: TF-IDF vectorization (includes tokenization internally)
# TF-IDF converts text to numerical features, weighting terms by importance
vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
X = vectorizer.fit_transform(texts)

# Split data into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.2, random_state=42)

# Train Naive Bayes classifier
# Naive Bayes is suitable for text classification as it assumes independence of features
model = MultinomialNB()
model.fit(X_train, y_train)

# Evaluate on test set (optional, but good practice)
accuracy = model.score(X_test, y_test)
print(f"Model accuracy on test set: {accuracy:.2f}")

# Save the trained model and vectorizer
with open('model.pkl', 'wb') as f:
    pickle.dump((model, vectorizer), f)

print("Model trained and saved as model.pkl")