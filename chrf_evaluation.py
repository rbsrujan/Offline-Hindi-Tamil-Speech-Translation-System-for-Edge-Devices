import pandas as pd
from sacrebleu.metrics import BLEU, CHRF

print("Reading verification_results.csv...")

df = pd.read_csv("verification_results.csv")

predictions = df["our_translation"].fillna("").astype(str).tolist()
references = [df["google_translation"].fillna("").astype(str).tolist()]

print("Calculating metrics...\n")

# BLEU
bleu = BLEU()
bleu_score = bleu.corpus_score(predictions, references)

# chrF++
chrf = CHRF(word_order=2)
chrf_score = chrf.corpus_score(predictions, references)

print("=" * 40)
print("Evaluation Results")
print("=" * 40)

print(f"BLEU Score   : {bleu_score.score:.2f}")
print(f"chrF++ Score : {chrf_score.score:.2f}")
print("=" * 40)