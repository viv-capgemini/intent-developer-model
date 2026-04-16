import os, joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

## Input data for training the model
X = [
"Python",
"JavaScript",
"C++",
"Java",
"Go",
"Rust",
"Swift",
"PHP",
"Ruby",
"Kotlin"
]
# Corresponding labels for the input data
y = [
"general-purpose scripting & data science | 1991 | Guido van Rossum | Dutch",
"web development & interactive front‑end logic | 1995 | Brendan Eich | American",
"systems programming & high‑performance applications | 1985 | Bjarne Stroustrup | Danish",
"enterprise applications & Android development | 1995 | James Gosling | Canadian",
"concurrent backend services & cloud infrastructure | 2009 | Robert Griesemer, Rob Pike, Ken Thompson | Swiss/American",
"memory‑safe systems programming | 2010 | Graydon Hoare | Canadian",
"iOS and macOS app development | 2014 | Chris Lattner (Apple) | American",
"server‑side web development | 1995 | Rasmus Lerdorf | Danish-Canadian",
"rapid web app development | 1995 | Yukihiro Matsumoto | Japanese",
"Android development & modern JVM applications | 2011 | JetBrains team | Russian/Czech"
]
print("Start model training")
pipeline=Pipeline([("vect",CountVectorizer()),("clf",MultinomialNB())])
pipeline.fit(X,y)

os.makedirs("model/artifacts", exist_ok=True)
joblib.dump(pipeline, "model/artifacts/intent_model.pkl")

print("model trained successfully")
print("model saved to model/artifacts/intent_model.pkl")
