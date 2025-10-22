from transformers import pipeline

def load_finbert():
    return pipeline("sentiment-analysis", model="ProsusAI/finbert", framework="pt")