import os
import requests

HF_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")

MODEL = "microsoft/DialoGPT-medium"
API_URL = f"https://api-inference.huggingface.co/models/{MODEL}"

HEADERS = {
    "Content-Type": "application/json"
}

if HF_TOKEN:
    HEADERS["Authorization"] = f"Bearer {HF_TOKEN}"

class HFClient:
    def generate(self, prompt, max_tokens=256):
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": max_tokens,
                "temperature": 0
            },
            "options": {
                "use_cache": False
            }
        }

        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)
        response.raise_for_status()

        data = response.json()
        return data[0]["generated_text"]
