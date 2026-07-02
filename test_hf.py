from huggingface_hub import hf_hub_download

file = hf_hub_download(
    repo_id="ai4bharat/indictrans2-indic-indic-1B",
    filename="config.json"
)

print(file)