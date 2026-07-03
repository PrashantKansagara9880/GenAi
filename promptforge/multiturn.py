from pyexpat.errors import messages

from groq import Groq
import gradio as gr
import os
from dotenv import load_dotenv
load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))


def chat(user_string,history):
    messages=[
    {
        "role":"system",
        "content":"You are a helpful assistant."},
    ]

    for msg in history:
        
        messages.append(
            {
                "role":msg["role"],
                "content": msg["content"][0]["text"]    
            }
        )
    messages.append(
        {"role":"user","content":user_string}
    )
    print(massages,end="\n\n")
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=massages,
        stream=True,
        temperature=0.7
    )
    assistant_message=""
    for chunk in response:
        
        text= chunk.choices[0].delta.content or ""
        assistant_message+=text
        yield assistant_message
    
gr.ChatInterface(
    fn=chat,
    title="Multiturn Chat with Groq"
).launch()
