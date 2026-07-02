from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "ai4bharat/indictrans2-indic-indic-1B",
    trust_remote_code=True
)

print("SPECIAL TOKENS:")
print(tokenizer.all_special_tokens)

print("\nADDITIONAL SPECIAL TOKENS:")
print(tokenizer.additional_special_tokens)