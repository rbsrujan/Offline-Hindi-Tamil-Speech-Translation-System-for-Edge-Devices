from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "ai4bharat/indictrans2-indic-indic-1B",
    trust_remote_code=True
)

print(tokenizer)

print("\nAttributes:")
for item in dir(tokenizer):
    if not item.startswith("_"):
        print(item)