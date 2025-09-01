from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import pandas as pd

def match_resume_to_jobs(resume_text, job_descriptions):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    resume_embedding = model.encode([resume_text])
    job_embeddings = model.encode(job_descriptions['description'].tolist())
    scores = cosine_similarity(resume_embedding, job_embeddings)[0]
    job_descriptions['score'] = scores
    return job_descriptions.sort_values(by='score', ascending=False)

# Project by Bangla Tarun
# Email: mudhirajtarun04@gmail.com
# Mobile: 8328057396