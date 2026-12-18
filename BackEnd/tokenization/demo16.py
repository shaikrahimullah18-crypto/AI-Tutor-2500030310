# to read the text from a corpus file and tokenize it using GPT-2 tokenizer
 
from transformers import AutoTokenizer
 
# tensor operations
import torch
 
# import pad_sequence to pad the sequences to the same length
from torch.nn.utils.rnn import pad_sequence
 
# load the GPT-2 tokenizer
tokenizer = AutoTokenizer.from_pretrained("gpt2")
 
# read the text from a corpus file (corpus.txt) and tokenize it using GPT-2 tokenizer
with open("corpus.txt", "r", encoding="utf-8") as file:
    corpus = file.read()
 
print("Complete Corpus:", corpus)
 
user_text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
user_encoded_input = tokenizer(user_text,add_special_tokens=False)
 
user_token_ids = user_encoded_input["input_ids"]
 
user_tokens = tokenizer.convert_ids_to_tokens(user_token_ids)
 
 
print("User Input:", user_text)
print("User Tokens:", user_tokens)
print("User Token IDs:", user_token_ids)
 
print("User Input Attention Mask:", user_encoded_input["attention_mask"])