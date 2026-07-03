# Week 1 – Prompt Engineering with Groq & Gradio

> A collection of beginner-friendly GenAI applications demonstrating prompt engineering, multi-turn conversations, streaming responses, system prompts, few-shot prompting, and persona-based AI assistants using the Groq API and Gradio.

---

## 📌 Overview

This week's objective was to understand how Large Language Models (LLMs) behave under different prompting techniques and how to build interactive AI applications.

The projects gradually progress from a simple chatbot to an advanced multi-persona assistant that demonstrates several prompt engineering techniques.

---

# 📂 Project Structure

```
week1-promptforge/
│
├── app.py                 # Multi-persona AI assistant
├── firstaiapp.py          # First multi-turn chatbot
├── multiturn.py           # Streaming chatbot with conversation history
├── requirements.txt
├── README.md
└── .env                   # (ignored)
```

---

# 🎯 Learning Objectives

During this week I learned:

- Prompt Engineering fundamentals
- System Prompts
- Few-shot Prompting
- Multi-turn Conversations
- Persona Design
- Streaming LLM Responses
- Temperature Control
- Gradio ChatInterface
- Groq Python SDK
- Secure API key management using `.env`

---

# 🚀 Applications

---

## 1. Streaming Chatbot (`multiturn.py`)

### Features

- Real-time streaming responses
- Conversation memory
- Uses Groq API
- Built with Gradio

### Concepts Learned

- Chat completion API
- Conversation history
- Streaming tokens
- Yielding responses in Gradio

---

## 2. First AI Chat Application (`firstaiapp.py`)

A beginner implementation of a multi-turn chatbot.

### Features

- Chat history
- Streaming output
- Uses Groq's Llama 3.3 70B model

### Concepts Learned

- Message formatting
- Role-based prompting
- Building message history
- LLM conversations

---

## 3. Prompt Engineering Playground (`app.py`)

This is the primary project of Week 1.

A configurable AI assistant that changes its behavior depending on the selected persona.

### Available Personas

### 📚 Technical Explainer

Designed to teach technical concepts.

Features:

- Beginner-friendly explanations
- Analogies
- Step-by-step teaching
- Key takeaways

Prompt Engineering Technique:

- System Prompt
- Few-shot Prompting

---

### ⚖️ Debate Coach

Designed to improve critical thinking.

Produces:

- Arguments For
- Arguments Against
- Trade-offs
- Balanced Conclusion

Prompt Engineering Technique:

- Structured Prompting
- Persona Prompting
- Few-shot Learning

---

### 💻 Code Reviewer

Acts like a senior software engineer.

Provides:

- Bug detection
- Code quality review
- Security analysis
- Suggestions
- Overall rating

Output is forced into valid JSON using prompt engineering.

Prompt Engineering Technique:

- JSON Constrained Output
- Few-shot Examples
- Structured Prompt

---

### ✍️ Creative Writer

Creates stories with:

- Rich descriptions
- Emotional writing
- Natural dialogue
- Strong imagery

Prompt Engineering Technique:

- Style Prompting
- Persona Prompting
- Few-shot Prompting

---

# 🧠 Prompt Engineering Techniques Demonstrated

## 1. System Prompt

Each assistant receives a detailed system prompt describing:

- Role
- Behaviour
- Rules
- Output style

Example:

```
You are an expert technical educator...
```

---

## 2. Few-shot Prompting

Each persona is provided with multiple example conversations before the actual user prompt.

Example:

```
User:
What is recursion?

Assistant:
Recursion is...
```

This helps the model imitate the desired response style.

---

## 3. Persona Prompting

Instead of changing the model, different personalities are created using prompts.

Examples:

- Technical Teacher
- Debate Coach
- Code Reviewer
- Creative Writer

---

## 4. Structured Output Prompting

The Code Reviewer is instructed to always return valid JSON.

Example:

```json
{
  "issues": [],
  "suggestions": [],
  "strengths": [],
  "overall_rating": "9"
}
```

---

## 5. Temperature Control

The interface allows users to adjust the creativity of the model.

Lower temperature:

- More deterministic
- Better for technical tasks

Higher temperature:

- More creative
- Better for storytelling

---

## 6. Multi-turn Conversations

Conversation history is appended to every request so the assistant remembers previous messages.

---

## 7. Streaming Responses

Instead of waiting for the full answer, tokens are streamed live for a better user experience.

---

# 🛠️ Technologies Used

- Python
- Gradio
- Groq SDK
- Llama 3.3 70B Versatile
- python-dotenv

---

# ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd week1-promptforge
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=YOUR_API_KEY
```

---

# ▶️ Running the Projects

Streaming chatbot

```bash
python multiturn.py
```

First AI app

```bash
python firstaiapp.py
```

Prompt Engineering Playground

```bash
python app.py
```

---

# 📖 Key Concepts Practiced

- Prompt Engineering
- System Prompts
- Few-shot Prompting
- Multi-turn Conversations
- Persona Design
- Structured Output
- JSON Prompting
- Streaming Responses
- Temperature Tuning
- Gradio Interfaces

---

# 📚 Future Improvements

- Add Retrieval-Augmented Generation (RAG)
- Add memory using LangGraph
- Support image inputs
- Add document upload
- Add function/tool calling
- Save conversation history
- Deploy using Hugging Face Spaces

---

# 🙏 Acknowledgements

- Groq API
- Gradio
- Llama 3.3 70B Versatile

---

**Week 1 Summary**

This week focused on understanding how prompt engineering can dramatically change the behavior of Large Language Models without changing the underlying model itself. Through progressively complex applications, I explored system prompts, few-shot learning, persona design, structured outputs, streaming responses, and multi-turn conversations while building interactive AI applications using Groq and Gradio.