from comet import download_model

print("Downloading COMET model...")

model_path = download_model("Unbabel/wmt22-comet-da")

print(model_path)