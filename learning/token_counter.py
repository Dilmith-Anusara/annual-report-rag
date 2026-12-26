from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
  "BAAI/bge-small-en-v1.5",
  cache_dir=".cache/huggingface/hub",  
)

def count_tokens(text):
  return len(tokenizer.tokenize(text))

