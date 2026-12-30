import json

import numpy as np
from sentence_transformers import SentenceTransformer

from splitter import split_by_size

model_name = "Qwen/Qwen3-Embedding-0.6B"
instruction = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery:"

def load_chunks():
  with open("data/pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

  return split_by_size(pages)

def load_embeddings():
  return np.load("data/qwen_embeddings.npy")

def load_model():
  return SentenceTransformer(model_name, cache_folder=".cache/huggingface/hub")

def keep_one_report(results, report):
  kept = []

  for result in results:
    if result["report"] == report:
      kept.append(result)

  return kept


def keep_one_per_page(results):
  kept = []
  seen_pages = []

  for result in results:
    page = [result["report"], result["page"]]

    if page not in seen_pages:
      seen_pages.append(page)
      kept.append(result)

  return kept

def search(search_text, report, chunks, chunk_embeddings, model, how_many=5):
  text_embedding = model.encode(instruction + search_text)
  similarities = model.similarity(text_embedding, chunk_embeddings)[0]
  results = []

  for number in similarities.argsort(descending=True).tolist():
    results.append(chunks[number])

  results = keep_one_report(results, report)
  results = keep_one_per_page(results)

  return results[:how_many]