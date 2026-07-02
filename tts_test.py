from TTS.api import TTS

print("Loading XTTS model...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

print("Model loaded!")

print("Multi speaker:", tts.is_multi_speaker)
print("Multi lingual:", tts.is_multi_lingual)

print("Languages:")
print(tts.languages)

print("\nSpeakers:")
print(tts.speakers)