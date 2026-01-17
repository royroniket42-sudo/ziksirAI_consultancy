import os
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def match_startup_to_prof(startup_problem, professors):
    startup_emb = get_embedding(startup_problem)

    prof_embeddings = []
    for prof in professors:
        prof_embeddings.append(
            get_embedding(prof["expertise"])
        )

    scores = cosine_similarity([startup_emb], prof_embeddings)[0]
    best_idx = int(np.argmax(scores))

    return professors[best_idx], float(scores[best_idx])