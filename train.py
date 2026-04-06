import json
#load dataset
with open('intents.json') as f:
    data = json.load(f)
X = []  # questions
y = []  # intents

for intent in data['intents']:
    for pattern in intent['patterns']:
        X.append(pattern)
        y.append(intent['tag'])

#preprocessing
import nltk
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def preprocess(text):
    words = nltk.word_tokenize(text.lower())
    return " ".join([stemmer.stem(w) for w in words])


from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

#train
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_vec, y)