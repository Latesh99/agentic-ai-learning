from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="novita",
    api_key="YOUR_HF_TOKEN_HERE"
)

response = client.chat.completions.create(
    model="meta-llama/Llama-3.3-70B-Instruct",
    messages=[
        {"role": "user", "content": "Explain what a Python function is in 3 lines?"}
    ]
)

print(response.choices[0].message.content)