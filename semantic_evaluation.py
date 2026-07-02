import pandas as pd
import matplotlib.pyplot as plt
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score
import numpy as np

print("Loading Sentence-BERT model...")

# Multilingual model (supports Tamil)
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

print("Reading CSV...")

df = pd.read_csv("verification_results.csv")

similarities = []

actual = []
predicted = []

THRESHOLD = 0.85

print("\nCalculating Semantic Similarities...\n")

for i, row in df.iterrows():

    our = str(row["our_translation"])
    google = str(row["google_translation"])

    emb1 = model.encode([our])
    emb2 = model.encode([google])

    score = cosine_similarity(emb1, emb2)[0][0]

    similarities.append(round(score * 100, 2))

    # Google is treated as reference
    actual.append(1)

    if score >= THRESHOLD:
        predicted.append(1)
    else:
        predicted.append(0)

    print(f"{i+1}/100  Similarity = {score:.3f}")

df["Semantic Similarity (%)"] = similarities

df.to_csv(
    "verification_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nAverage Similarity:",
      round(np.mean(similarities),2),
      "%")

accuracy = accuracy_score(actual, predicted)
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("\nAccuracy :", round(accuracy*100,2),"%")
print("Precision:", round(precision*100,2),"%")
print("Recall   :", round(recall*100,2),"%")
print("F1 Score :", round(f1*100,2),"%")

cm = confusion_matrix(actual, predicted)

plt.figure(figsize=(5,5))
plt.imshow(cm)

plt.xticks([0,1],["Incorrect","Correct"])
plt.yticks([0,1],["Incorrect","Correct"])

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Semantic Similarity Confusion Matrix")

for i in range(2):
    for j in range(2):
        plt.text(j,i,str(cm[i,j]),
                 ha="center",
                 va="center",
                 fontsize=14)

plt.colorbar()

plt.savefig("semantic_confusion_matrix.png")

print("\nSaved semantic_confusion_matrix.png")