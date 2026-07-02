import subprocess

text = "வணக்கம்"

print("Text:", text)

result = subprocess.run(
    [
        r".\piper\piper\piper.exe",
        "--model",
        r".\models\ta_IN-Valluvar-medium.onnx",
        "--output_file",
        "python_test.wav",
    ],
    input=text,
    text=True,
    encoding="utf-8",
)

print("Done!")