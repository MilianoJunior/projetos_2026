import requests

url = "https://api.openai.com/v1/chat/completions"
headers = {"Authorization": "Bearer SUA_CHAVE_API"}
data = {
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Olá, tudo bem?"}]
}

response = requests.post(url, headers=headers, json=data)
print(response.json())