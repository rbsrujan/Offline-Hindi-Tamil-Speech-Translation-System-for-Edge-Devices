from TTS.api import TTS

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

tts.tts_to_file(
    text="வணக்கம், இது ஒரு சோதனை.",
    speaker_wav="reference.wav",   # your 5–10 second clean voice sample
    language="ta",
    file_path="tamil_test.wav"
)

print("Done!")