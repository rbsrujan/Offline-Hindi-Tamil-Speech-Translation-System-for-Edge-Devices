import pandas as pd
from deep_translator import GoogleTranslator

# Read existing results
df = pd.read_csv("verification_results.csv")

google_translations = []

print("Translating with Google...\n")

translator = GoogleTranslator(source="hi", target="ta")

for i, row in df.iterrows():

    hindi = row["hindi"]

    try:
        tamil = translator.translate(hindi)
    except Exception as e:
        print(f"Error at row {i+1}: {e}")
        tamil = ""

    google_translations.append(tamil)

    print(f"{i+1}/{len(df)} Done")

# Add new column
df["google_translation"] = google_translations

# Save
df.to_csv(
    "verification_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nFinished!")
print("Google translations saved.")
