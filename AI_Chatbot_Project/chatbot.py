# Figure 4.5: Chatbot NLP Logic
import random
import json
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

with open('intents.json') as file:
    intents = json.load(file)

def get_response(user_input):
    for intent in intents['intents']:
        if user_input.lower() in intent['patterns']:
            return random.choice(intent['responses'])
    return "I'm sorry, I didn't quite understand that."