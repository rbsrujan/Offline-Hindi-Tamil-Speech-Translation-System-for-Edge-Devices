import pandas as pd
import subprocess
import sys

python = sys.executable

df = pd.read_csv("dataset.csv")

translations = []

for i, row in df.iterrows():

    hindi = row["hindi"]

    # Write sentence for translate.py
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(hindi)

    # Run your existing translator
    subprocess.run([python, "translate.py"])

    # Read translated Tamil
    with open("translation.txt", "r", encoding="utf-8") as f:
        tamil = f.read().strip()

    translations.append(tamil)

    print(f"{i+1}/{len(df)} Done")

df["our_translation"] = translations

df.to_csv(
    "verification_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Finished!")