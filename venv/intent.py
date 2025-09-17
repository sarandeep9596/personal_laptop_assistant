import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

df=pd.read_csv('../dataset/intents_dataset.csv')

model=SentenceTransformer('all-MiniLM-L6-v2')

embeddings = model.encode(df['text'].tolist())
labels = df['label'].tolist()

def detect_intent(user_query, threshold=0.6):
    query_emb = model.encode(user_query)
    sims = cosine_similarity([query_emb], embeddings)[0]
    best_idx = np.argmax(sims)
    best_score = sims[best_idx]

    if best_score < threshold:
        return "unknown"
    return labels[best_idx]
