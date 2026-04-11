import os
os.environ["HF_TOKEN"]="YOUR_HF_TOKEN_HERE"
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="together",
    api_key=os.environ.get("HF_TOKEN")
)

convensation_history = [
    {
        "role":"system",
        "content":"you are a helpful AI learning assistant. Kepp answers short and simple."
    }
]

def chat(user_message):
    convensation_history.append(
        {
            "role":"user",
            "content":user_message
        }
    )

    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct",
        messages=convensation_history,
        temperature=0.3,
        max_tokens=300
    )

    ai_reply = response.choices[0].message.content

    convensation_history.append({
        "role":"assistant",
        "content":ai_reply
    })
    return ai_reply

print("="*40)
print("  AI Chatbot with Memory")
print("="*40)
print("Type 'exit' to stop.\n")

while True:
    user_input=input("You: ")

    if user_input.lower()=="exit":
        print("goodbye!")
        break

    reply=chat(user_input)
    print(f"AI: {reply}\n")