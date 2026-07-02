import pandas as pd
from sacrebleu import corpus_bleu
from difflib import SequenceMatcher
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv("verification_results.csv")

references = []
predictions = []

similarities = []
actual = []
predicted = []

THRESHOLD = 0.90

for _, row in df.iterrows():

    ref = str(row["google_translation"]).strip()
    pred = str(row["our_translation"]).strip()

    references.append([ref])
    predictions.append(pred)

    similarity = SequenceMatcher(None, pred, ref).ratio()

    similarities.append(round(similarity * 100, 2))

    # Google is our reference
    actual.append(1)

    if similarity >= THRESHOLD:
        predicted.append(1)
    else:
        predicted.append(0)

# Save similarity
df["Similarity(%)"] = similarities

# BLEU
bleu = corpus_bleu(predictions, references)

print("\nBLEU Score:", round(bleu.score,2))

# Metrics
accuracy = accuracy_score(actual, predicted)
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("Accuracy :", round(accuracy*100,2),"%")
print("Precision:", round(precision*100,2),"%")
print("Recall   :", round(recall*100,2),"%")
print("F1 Score :", round(f1*100,2),"%")

# Save updated CSV
df.to_csv("verification_results.csv",
          index=False,
          encoding="utf-8-sig")

# Confusion Matrix
cm = confusion_matrix(actual, predicted)

plt.figure(figsize=(5,5))
plt.imshow(cm)

plt.xticks([0,1],["Incorrect","Correct"])
plt.yticks([0,1],["Incorrect","Correct"])

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")

for i in range(2):
    for j in range(2):
        plt.text(j,i,str(cm[i,j]),
                 ha="center",
                 va="center",
                 fontsize=14)

plt.colorbar()

plt.savefig("confusion_matrix.png")

print("\nSaved confusion_matrix.png")
print("Saved verification_results.csv")