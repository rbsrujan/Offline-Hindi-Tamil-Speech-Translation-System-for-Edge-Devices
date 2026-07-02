from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "ai4bharat/indictrans2-indic-indic-1B",
    trust_remote_code=True
)

for item in dir(tokenizer):
    if "lang" in item.lower():
        print(item)