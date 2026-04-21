# intent-developer-model
This small project demonstrates:
- Training a tiny text classifier.
- Saving the model artifact.
- Serving predictions via a FastAPI API (`/predict`).
- Change port to 8000 as ERR_UNSAFE_PORT is a browser restriction (Chrome blocks port 6000), so I switched my host mapping to a safe port.

## CountVectorizer
- CountVectorizer is one of the simplest and most effective ways to turn your text dataset into numerical features for an intent‑classification model. 
- This model uses CountVectorizer to convert text into token counts, and MultinomialNB as the classifier.

## Quick start (local)
1. Create a virtualenv and install:
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

2. Train the model:
    python model/train.py
    This will create `model/artifacts/intent_model.pkl`.

3. Run the API:
    python3 src/api/app.py
    The API will be available at http://127.0.0.1:8000

4. Run the model Using Web Server Gateway Interface(wsgi)
   `gunicorn --workers 4 --bind 0.0.0.0:8000 wsgi:app`

5. Example request:
    curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{"text":"PHP"}'

    Response:
    {
        "details": "server\u2011side web development | 1995 | Rasmus Lerdorf | Danish-Canadian"
    }
## Troubleshooting

If port 8000 is busy, free it first:

- `lsof -nP -iTCP:8000 -sTCP:LISTEN`
- `kill <pid>`
