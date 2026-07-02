from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import time

MODEL_NAME = "ai4bharat/indictrans2-indic-indic-1B"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

print("Loading model...")
model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

with open("long_hindi.txt", "r", encoding="utf-8") as f:
    text = f.read()

input_text = f"hin_Deva tam_Taml {text}"

inputs = tokenizer(
    input_text,
    return_tensors="pt"
)

start = time.time()

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=4000
    )

end = time.time()

translated_text = tokenizer.batch_decode(
    outputs,
    skip_special_tokens=True
)[0]

print("\n===== FULL OUTPUT =====\n")
print(translated_text)
print("\nWords:", len(text.split()))
print("Tokens:", inputs["input_ids"].shape[1])
print("Output words:", len(translated_text.split()))
print("Latency:", round(end - start, 2), "seconds")
print("Translation Successful!")