import random
from train import preprocess
from train import vectorizer
from train import model
from train import data


import random

def get_response(user_input):
    processed = preprocess(user_input)
    vec = vectorizer.transform([processed])
    intent = model.predict(vec)[0]

    for i in data['intents']:
        if i['tag'] == intent:
            return random.choice(i['responses'])

