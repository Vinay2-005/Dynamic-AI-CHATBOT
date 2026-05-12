import json
import random
import nltk
from nltk.stem import WordNetLemmatizer

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

# Load intents file
with open("intents.json", "r") as file:
    data = json.load(file)

# Clean sentence
def clean_up_sentence(sentence):
    words = nltk.word_tokenize(sentence)
    words = [lemmatizer.lemmatize(word.lower()) for word in words]
    return words

# Find matching intent
def chatbot_response(msg):
    words = clean_up_sentence(msg)

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_words = clean_up_sentence(pattern)

            if any(word in words for word in pattern_words):
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand that."