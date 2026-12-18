# demonstrate GPT-2 tokenization, token IDs and attention mask
import os
os.environ["USE_TORCH"] = "0"
os.environ["USE_TF"] = "0"

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")

text = input("Enter a sentence: ") or "What is artificial intelligence?"

# np means numpy arrays (avoids loading blocked PyTorch DLLs on Windows)
encoded_input = tokenizer(text, return_tensors="np", add_special_tokens=True)

token_ids = encoded_input["input_ids"]
tokens = tokenizer.convert_ids_to_tokens(token_ids[0])
attention_mask = encoded_input["attention_mask"]

print("Original Sentence:", text)
print("Number of tokens:", len(tokens))
print("Tokens:", tokens)
print("Token IDs:", token_ids[0])
print("Attention Mask:", attention_mask[0])