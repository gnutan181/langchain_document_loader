import tiktoken
# Encoding	    Used For
# cl100k_base	GPT-4, GPT-3.5, embeddings
# o200k_base	Newer OpenAI models with larger vocabularies
# p50k_base	    Codex / older code models
# r50k_base  	GPT-3 (legacy)

# encoding = tiktoken.get_encoding("cl100k_base")

encoding = tiktoken.encoding_for_model("gpt-4")
tokens = encoding.encode("Hello World!")

print(len(tokens))

text = encoding.decode(tokens)

print(text)