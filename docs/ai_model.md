# AI Model

## Overview

The AI model in this project combines Natural Language Processing (NLP), Machine Learning (ML), and Retrieval-Augmented Generation (RAG) techniques to provide health advice based on user symptoms. The system retrieves relevant information from a pre-defined set of health FAQs rather than generating new content, ensuring responses are grounded in curated knowledge.

## Key Technologies

### Natural Language Processing (NLP)
- **TF-IDF Vectorization**: Converts text inputs into numerical vectors by calculating Term Frequency-Inverse Document Frequency. This technique weighs words by their importance in the document relative to the entire corpus, filtering out common stop words like "the" and "is".
- **Tokenization**: Uses NLTK for breaking down text into individual words or tokens, enabling further processing.

### Machine Learning (ML)
- **Naive Bayes Classifier**: A probabilistic classifier trained on sample symptom data to categorize symptoms as "normal" (0) or "serious" (1). While trained, the current implementation primarily uses retrieval for responses.
- **Cosine Similarity**: Measures the cosine of the angle between two vectors to determine how similar they are. Used to find the most relevant FAQ question matching the user's input.

### Retrieval-Augmented Generation (RAG)
- **Retrieval Mechanism**: Instead of generating responses from scratch, the system retrieves the most similar pre-written FAQ answer based on vector similarity.
- **Knowledge Base**: A JSON file containing health FAQs with questions as keys and answers as values.
- **Similarity Matching**: For each user query, the system:
  1. Vectorizes the query using TF-IDF.
  2. Computes cosine similarity with all FAQ question vectors.
  3. Returns the answer corresponding to the highest similarity score.

## Model Training and Usage

### Training
- The `train_model.py` script trains a Multinomial Naive Bayes model on sample symptom texts.
- Data includes labeled examples of normal and serious symptoms.
- The trained model and vectorizer are pickled for later use.

### Prediction and Retrieval
- The `predict.py` module loads the trained model and FAQ data.
- The `retrieve_relevant_faq` function performs the RAG retrieval:
  - Vectorizes the user input.
  - Calculates similarities with FAQ questions.
  - Returns the best-matching answer.
- Note: While a classification model exists, the primary response mechanism is retrieval-based for accuracy and safety.

## Advantages of This Approach

- **Reliability**: Responses are based on pre-verified FAQs, reducing the risk of generating incorrect medical advice.
- **Explainability**: Users receive information directly from a knowledge base, making responses more transparent.
- **Scalability**: New FAQs can be easily added to the JSON file without retraining the model.
- **Safety**: Includes disclaimers emphasizing that AI advice is not a substitute for professional medical help.

## Limitations and Future Improvements

- The current FAQ set is limited; expanding it would improve coverage.
- The similarity-based retrieval may not handle complex or multi-symptom queries optimally.
- Future versions could incorporate more advanced language models for better understanding and generation.