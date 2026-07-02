from transformers import AutoModelForSeq2SeqLM

print("Loading model...")

model = AutoModelForSeq2SeqLM.from_pretrained(
    "ai4bharat/indictrans2-indic-indic-1B",
    trust_remote_code=True
)

print("MODEL LOADED SUCCESSFULLY!")