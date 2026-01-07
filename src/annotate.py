import pandas as pd

df = pd.read_csv("data/raw_text.csv")

def annotate_sentiment(text):
    text = text.lower()
    if "love" in text or "happy" in text:
        return "Positive"
    elif "bad" in text or "not useful" in text:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["text"].apply(annotate_sentiment)

df.to_csv("output/labeled_text.csv", index=False)

print("✅ Text annotation completed.")
