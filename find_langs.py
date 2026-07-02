from transformers import AutoTokenizer
import inspect

tokenizer = AutoTokenizer.from_pretrained(
    "ai4bharat/indictrans2-indic-indic-1B",
    trust_remote_code=True
)

print(inspect.getsource(tokenizer._tokenize))