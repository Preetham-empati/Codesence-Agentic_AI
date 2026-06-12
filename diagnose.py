import json

err = "model 'llama3' not found"
model = "llama3"
text = f'{{"issues":[],"summary":"⚠️ Ollama Error: {err}. Please run: `ollama pull {model}`"}}'

try:
    parsed = json.loads(text)
    print("Success parsing JSON!")
    print("Keys:", list(parsed.keys()))
    print("Summary length:", len(parsed["summary"]))
except Exception as e:
    print("JSON Load failed:", e)
