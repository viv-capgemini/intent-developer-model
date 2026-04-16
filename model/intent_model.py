import joblib

class IntentModel:
    def __init__(self, path="model/artifacts/intent_model.pkl"):
        self.pipeline = joblib.load(path)

    def predict(self, text):
        pred = self.pipeline.predict([text])[0]
        return {"inventor details": pred}
