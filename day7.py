import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Model setup — one line, no wrapper needed
chat_model = ChatGroq(
    model="llama-3.3-70b-versatile",  # same Llama model, served by Groq
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
    max_tokens=200,
)

# Exact same messages format as before
messages = [
    SystemMessage(content="You are a helpful AI teacher."),
    HumanMessage(content="What is machine learning?"),
]

response = chat_model.invoke(messages)
print(response.content)

prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful AI teacher. Explain things Simply"),
    ("human","{topic}")
])

parser=StrOutputParser()
chain=prompt|chat_model|parser

print("\n--- Chain invoke ---")
print(chain.invoke({"topic": "What is a neural network?"}))

print("\n--- Same chain, different input ---")
print(chain.invoke({"topic": "What is Python used for?"}))

