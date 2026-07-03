from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import os 
import shutil
import gradio as gr
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
CURRENT_FILE=None
if os.path.exists("./chroma_store"):
    shutil.rmtree("./chroma_store")

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
embedding_model=HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={"device":"cpu"}
    )

def indexing(file):
    path=file.name
    loader=PyPDFLoader(path)
    pages=loader.load()
    name=os.path.basename(file.name)
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        length_function=len
    )
    chunks=splitter.split_documents(pages)

    allchunks=[]
    i=0
    for chunk in chunks:
        chunk.metadata["source"]=name
        chunk.metadata["page"]=chunk.metadata.get("page",0)+1
        allchunks.append(chunk) 
        i+=1

    

    vectorstore=Chroma.from_documents(
        documents=allchunks,
        embedding=embedding_model,
        collection_name="user1",
        persist_directory="./chroma_store"
    )

def retrival(query):
    
    

    vectorstore=Chroma(
        collection_name="user1",
        embedding_function=embedding_model,
        persist_directory="./chroma_store"
    )

    retriver=vectorstore.as_retriever(search_kwargs={"k":5})
    context_chunks=retriver.invoke(query)
    return context_chunks



def mainwork(query,history,file):
    
    global CURRENT_FILE

    if file is not None:
        if CURRENT_FILE != file.name:
            indexing(file)
            CURRENT_FILE = file.name

    
    contextchunks=retrival(query)
    context="\n\n".join([
        f"[Source {i}: {doc.metadata.get('source','?')}, page {doc.metadata.get('page','?')}]\n{doc.page_content}"
        for i, doc in enumerate(contextchunks, 1)
    ])
    messages = [
        {
            "role": "system",
            "content": """
            You are DocBuddy, a helpful document assistant.

            Use the retrieved document context as the primary source of truth.

            Use the conversation history to understand follow-up questions,
            references, and pronouns such as:
            - it
            - this
            - that
            - these
            - these two
            - the previous concept

            When answering:
            1. Prefer information from the retrieved documents.
            2. Combine information from multiple retrieved chunks when needed.
            3. Explain concepts clearly and naturally.
            4. If the answer cannot be supported by the retrieved documents, say:
            'I don't have enough information in the uploaded documents to answer that.'
            5. Do not invent facts or citations.
        
            Always end with:

            Sources:
            - source name and page number
            """
        }
    ]
    for msg in history:
        messages.append({
            "role":msg["role"],
            "content":msg["content"]
        })
    messages.append({"role": "user",   "content": f"Context:\n{context}\n\nQuestion: {query}"})
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0,
        stream=True
    )
    accumulation=""
    for chunk in response:
        content=chunk.choices[0].delta.content or ""
        accumulation+=content
        yield accumulation

with gr.Blocks() as demo:
    with gr.Column():
        file=gr.File()
        gr.ChatInterface(
            fn=mainwork,
            additional_inputs=[file]
        )
demo.launch()



