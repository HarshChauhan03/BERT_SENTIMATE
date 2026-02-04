from transformers import pipeline

# Load BERT-based sentiment analysis model
classifier = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

# Test texts
texts = [
    "I absolutely loved this product!",
    "This was the worst service ever.",
    "It was okay, not too good not too bad."
]

# Predict sentiments
for text in texts:
    result = classifier(text)[0]
    print(f"Text: {text}")
    print(f"Predicted Sentiment: {result['label']}")
    print(f"Confidence Score: {result['score']:.3f}")
    print("-" * 50)
