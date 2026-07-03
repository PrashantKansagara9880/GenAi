from langchain_groq import ChatGroq
from tools import tools
from agent import Agent
import os
from dotenv import load_dotenv
import gradio as gr
import uuid
load_dotenv()

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

agent=Agent(llm,tools,10)

def chat(user_message,history,thread_id):
    answer, trace = agent.run(user_message, thread_id)
    history = history + [
    {"role": "user", "content": user_message},
    {"role": "assistant", "content": answer},
]
    return history, thread_id, trace


with gr.Blocks(title="AgentX — Research Agent") as demo:
    thread_id=gr.State(value=lambda:str(uuid.uuid4()))

    gr.Markdown("# 🤖 AgentX\nA research agent with web search, Wikipedia, and memory.")

    chatbot = gr.Chatbot(height=420, label="Conversation")
    msg_box = gr.Textbox(placeholder="Ask anything...", label="Your question")
    submit_btn = gr.Button("Send", variant="primary")


    with gr.Accordion("🔍 Agent Reasoning Trace", open=False):
        trace_box = gr.Textbox(
            label="Tools called during last response",
            lines=6, interactive=False
        )


    def handle_submit(message, history, session_id):
        return chat(message, history, session_id)
    
    submit_btn.click(
        handle_submit,
        inputs=[msg_box, chatbot, thread_id],
        outputs=[chatbot, thread_id, trace_box]
    ).then(lambda: "", outputs=msg_box)
    
    msg_box.submit(
        handle_submit,
        inputs=[msg_box, chatbot, thread_id],
        outputs=[chatbot, thread_id, trace_box]
    ).then(lambda: "", outputs=msg_box)

   
demo.launch()