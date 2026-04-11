from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="novita", 
    api_key="YOUR_HF_TOKEN_HERE"
    )

response_focused=client.chat.completions.create(
    model="meta-llama/Llama-3.3-70B-Instruct",
    temperature=0.1,
    messages=[
         {"role":"user","content":"write a one line description of AI"}

    ]
)

response_creative=client.chat.completions.create(
    model="meta-llama/Llama-3.3-70B-Instruct",
    temperature=1.5,
    messages=[
         {"role":"user","content":"write a one line description of AI"}

    ]
)

print("Focused")
print(response_focused.choices[0].message.content)
print("creative")
print(response_creative.choices[0].message.content)
