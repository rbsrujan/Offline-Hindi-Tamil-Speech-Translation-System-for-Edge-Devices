from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
from indicnlp.transliterate.unicode_transliterate import UnicodeIndicTransliterator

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

with open("output.txt", "r", encoding="utf-8") as f:
    hindi_text = f.read().strip()

print("\nHindi Text:")
print(hindi_text)

input_text = f"hin_Deva tam_Taml {hindi_text}"

inputs = tokenizer(
    input_text,
    return_tensors="pt"
)

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_length=256,
        num_beams=5
    )

translated_text = tokenizer.batch_decode(
    outputs,
    skip_special_tokens=True
)[0]

tamil_text = UnicodeIndicTransliterator.transliterate(
    translated_text,
    "hi",
    "ta"
)

print("\nTamil Translation:")
print(tamil_text)

with open("translation.txt", "w", encoding="utf-8") as f:
    f.write(tamil_text)

print("\nSaved to translation.txt")