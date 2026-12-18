# Calculate Query, Key and Value matrices using actual pretrained GPT-2 weights.
 
import torch
from transformers import GPT2Tokenizer, GPT2Model
 
# Load the pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Load the pretrained GPT-2 model
model = GPT2Model.from_pretrained("gpt2")
 
# Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Tokenize the input
inputs = tokenizer(text, return_tensors="pt")
input_ids = inputs["input_ids"]
 
# Get tokens
tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
 
# Get sequence length
seq_len = input_ids.shape[1]
 
# Check maximum input length
if seq_len > model.config.n_positions:
    raise ValueError("Input exceeds GPT-2 maximum context length.")
 
# Create position IDs
position_ids = torch.arange(seq_len).unsqueeze(0)
 
with torch.no_grad():
 
    # Get token embeddings
    token_embeddings = model.wte(input_ids)
 
    # Get positional embeddings
    position_embeddings = model.wpe(position_ids)
 
    # Combine embeddings
    embeddings = token_embeddings + position_embeddings
 
    # Select the first Transformer block
    block = model.h[0]
 
    # Apply layer normalization before attention
    hidden_states = block.ln_1(embeddings)
 
    # Generate combined Query, Key and Value projections
    qkv = block.attn.c_attn(hidden_states)
 
    # Get number of attention heads
    num_heads = model.config.n_head
 
    # Calculate dimension of each attention head
    head_dim = model.config.n_embd // num_heads
 
    # Reshape the combined QKV tensor
    qkv = qkv.view(1, seq_len, num_heads, 3 * head_dim)
 
    # Separate Query, Key and Value
    query, key, value = qkv.split(head_dim, dim=-1)
 
    # Rearrange dimensions for multi-head attention
    query = query.permute(0, 2, 1, 3)
    key = key.permute(0, 2, 1, 3)
    value = value.permute(0, 2, 1, 3)
 
# Display input details
print("\nInput Sentence:", text)
print("\nTokens:", tokens)
print("Token IDs:", input_ids.tolist())
 
# Display model configuration
print("\nHidden Dimension:", model.config.n_embd)
print("Number of Attention Heads:", num_heads)
print("Dimension of Each Head:", head_dim)
 
# Display actual tensor shapes
print("\nQuery Shape:", query.shape)
print("Key Shape:", key.shape)
print("Value Shape:", value.shape)
 
# Display first attention head preview
print("\nQuery Matrix (First Head, First 5 x 4):")
print(query[0, 0, :5, :4])
 
print("\nKey Matrix (First Head, First 5 x 4):")
print(key[0, 0, :5, :4])
 
print("\nValue Matrix (First Head, First 5 x 4):")
print(value[0, 0, :5, :4])