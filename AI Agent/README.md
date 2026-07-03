# Week 3 – Building a Custom AI Agent

This project is my implementation of a custom AI agent capable of answering questions by reasoning through multiple steps and using external tools whenever required.

Instead of generating a response immediately, the agent decides whether it already has enough information or if it should invoke one of the available tools. The reasoning process continues until sufficient information has been collected to produce the final answer.

The primary objective of this project was to understand how modern AI agents work internally by implementing the core execution loop myself.

---

## Features

- Custom agent implementation
- Multi-step reasoning
- Tool-based decision making
- Web search integration
- Wikipedia integration
- Current date tool
- Persistent conversation memory
- Reasoning trace visualization
- Interactive Gradio interface

---

# Project Structure

```
week3-custom-ai-agent/
│
├── agent.py
├── app.py
├── tools.py
├── requirements.txt
└── README.md
```

---

# Agent Workflow

```
                User Question
                      │
                      ▼
             Build Agent Prompt
                      │
                      ▼
               LLM Decision
                      │
        ┌─────────────┴─────────────┐
        │                           │
        ▼                           ▼
   Final Answer               Tool Required
                                      │
                                      ▼
                          Execute Selected Tool
                                      │
                                      ▼
                           Store Tool Result
                                      │
                                      ▼
                            Continue Reasoning
                                      │
                                      ▼
                              Final Response
```

---

# Available Tools

## Web Search

Uses DuckDuckGo to retrieve recent or real-time information.

Examples:

- Latest news
- Current events
- Live information
- Recent developments

---

## Wikipedia Search

Retrieves encyclopedic information from Wikipedia.

Useful for:

- Historical events
- Scientific concepts
- Definitions
- Notable personalities

---

## Current Date

Returns today's date.

This helps the agent answer questions that depend on the current date.

---

# How the Agent Works

The agent follows an iterative reasoning process.

For every user query it performs the following steps:

1. Build a prompt containing:
   - available tools
   - previous reasoning
   - conversation history
   - current user question

2. Ask the language model what to do next.

3. The model returns one of two JSON responses.

If a tool is required:

```json
{
    "action": "tool",
    "tool_name": "...",
    "tool_input": "..."
}
```

If enough information has been collected:

```json
{
    "action": "final",
    "answer": "..."
}
```

4. Tool outputs are added to the reasoning scratchpad.

5. The process repeats until the model decides it has enough information to answer.

---

# Conversation Memory

Each conversation is assigned a unique thread ID.

Conversation history is stored locally inside:

```
memory.json
```

This enables the agent to remember previous interactions within the same conversation.

---

# Reasoning Trace

For transparency and debugging, the application displays the reasoning trace used to generate the final response.

The trace includes:

- Tool selected
- Tool input
- Tool output

This makes it easier to understand how the agent arrived at its final answer.

---

# Technologies Used

- Python
- LangChain
- Groq
- Gradio
- DuckDuckGo Search
- Wikipedia API

---

# Installation

Install the required dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```
GROQ_API_KEY=YOUR_API_KEY
```

Run the application.

```bash
python app.py
```

---

# Why a Custom Agent?

The goal of this project was to understand the fundamental building blocks of an AI agent by implementing them from scratch.

During development I implemented the complete execution workflow myself, including:

- prompt construction
- reasoning loop
- tool selection
- tool execution
- conversation memory
- reasoning trace generation
- final response synthesis

Building these components manually provided a much deeper understanding of how modern AI agents operate internally.

---

# Alternative Approach

Developers looking for a higher-level abstraction can also explore **LangGraph's prebuilt ReAct agent**.

The prebuilt implementation offers a convenient way to build tool-using agents while allowing developers to focus more on application logic than agent orchestration.

This project intentionally focuses on implementing the core workflow manually as a learning exercise before moving to higher-level agent frameworks.

For more advanced implementations, the official LangGraph documentation and prebuilt ReAct agent examples are highly recommended.

---

# Current Limitations

- Sequential tool execution
- Local JSON-based memory
- Basic tool routing
- No long-term memory
- No parallel tool execution

---

# Future Improvements

- Database-backed memory
- Additional external tools
- Better error handling
- Streaming reasoning steps
- Multi-agent collaboration
- Human-in-the-loop approval
- LangGraph StateGraph implementation

---

# Feedback

This repository is part of my Generative AI learning journey.

If you find any bugs, have suggestions for improving the implementation, or know of a better approach, constructive feedback is always appreciated. Every suggestion helps me learn and improve.

---

# Acknowledgements

This project was built using:

- LangChain
- Groq
- Gradio
- DuckDuckGo Search
- Wikipedia API

Special thanks to the open-source community for building the tools and libraries that made this project possible.