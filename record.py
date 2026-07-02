import sounddevice as sd
from scipy.io.wavfile import write

fs = 16000
duration = 5

print("Speak Hindi...")

audio = sd.rec(
    int(duration * fs),
    samplerate=fs,
    channels=1,
    dtype='int16'
)

sd.wait()

write("recorded.wav", fs, audio)

print("Audio saved as recorded.wav")
