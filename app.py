import subprocess
import sys

print("=" * 50)
print("Hindi → Tamil Voice Translator")
print("=" * 50)

python_exe = sys.executable

print("\nStep 1: Recording...")
subprocess.run([python_exe, "record.py"])

print("\nStep 2: Speech Recognition...")
subprocess.run([python_exe, "asr.py"])

print("\nStep 3: Translation...")
subprocess.run([python_exe, "translate.py"])

print("\nStep 4: Tamil TTS...")
subprocess.run([python_exe, "tts.py"])

print("\nPipeline Completed!")
print("Tamil audio saved as tamil_output.wav")