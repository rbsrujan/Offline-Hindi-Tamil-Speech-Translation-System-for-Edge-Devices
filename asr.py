from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

segments, info = model.transcribe(
    "recorded.wav",
    language="hi"
)

text = ""

for segment in segments:
    text += segment.text

print("NORMAL:")
print(text)

print("\nREPR:")
print(repr(text))

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("\nSaved to output.txt")