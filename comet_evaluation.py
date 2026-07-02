import pandas as pd
from comet import load_from_checkpoint

MODEL_PATH = r"C:\Users\MY PC\.cache\huggingface\hub\models--Unbabel--wmt22-comet-da\snapshots\2760a223ac957f30acfb18c8aa649b01cf1d75f2\checkpoints\model.ckpt"

print("Loading COMET model...")
model = load_from_checkpoint(MODEL_PATH)

print("Reading CSV...")
df = pd.read_csv("verification_results.csv")

data = []

for _, row in df.iterrows():
    data.append({
        "src": str(row["hindi"]),
        "mt": str(row["our_translation"]),
        "ref": str(row["google_translation"])
    })

print(f"Evaluating {len(data)} sentences...\n")

result = model.predict(
    data,
    batch_size=8,
    gpus=0
)

print("\n========================")
print("COMET RESULTS")
print("========================")
print("Average COMET Score:", round(result.system_score, 4))

df["COMET"] = result.scores

df.to_csv(
    "verification_results_with_comet.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nSaved verification_results_with_comet.csv")