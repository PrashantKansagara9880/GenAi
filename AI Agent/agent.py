import json
from typing import Dict, List
from langchain_groq import ChatGroq
import os

class Agent:
    def __init__(self, llm, tools, max_steps=5):
        self.llm = llm
        self.tools = {tool.name: tool for tool in tools}
        self.max_steps = max_steps
        self.memory = {}
        if os.path.exists("memory.json"):
            with open("memory.json", "r") as f:
                self.memory = json.load(f)
        else:
            self.memory = {}

    def persist_memory(self):
        with open("memory.json", "w") as f:
         json.dump(self.memory, f, indent=4)


    def _build_prompt(self, user_query, scratchpad,history):
        tool_descriptions = "\n".join(
            f"- {name}" for name in self.tools.keys()
        )

        return f"""
        You are an AI Agent.

        Available tools:
        {tool_descriptions}

        You MUST respond ONLY with valid JSON.

        If you need a tool:

        {{
            "action": "tool",
            "tool_name": "<tool_name>",
            "tool_input": "<query>"
        }}

        If you have enough information:

        {{
            "action": "final",
            "answer": "<answer>"
        }}

        Conversation history:
        {history}

        Current user question:
        {user_query}

        Previous reasoning:
        {scratchpad}
        """
    
    
    def save_message(self, thread_id, role, content):

        if thread_id not in self.memory:
            self.memory[thread_id] = []

        self.memory[thread_id].append(
        {
            "role": role,
            "content": content
        }
    )
        self.persist_memory()


    def get_history(self, thread_id):

        return self.memory.get(thread_id, [])

    def final_summary(self,user_query,scratchpad,thread_id,history):
        summary_prompt = f"""
        History:
        {history}

        Question:
        {user_query}

        Collected facts:
        {scratchpad}

        Write a concise answer for the user.
        """
        answer = self.llm.invoke(summary_prompt).content
        self.save_message(thread_id,"assistant",answer)
        return answer
   
   
    def run(self, user_query,thread_id):
        scratchpad = ""

        self.save_message(
        thread_id,
        "user",
        user_query
    )
        history = self.get_history(thread_id)

        for step in range(self.max_steps):

            prompt = self._build_prompt(
                user_query=user_query,
                scratchpad=scratchpad,
                history=history
            )

            response = self.llm.invoke(prompt)
            text = response.content

            try:
                decision = json.loads(text)
            except Exception:
                return (f"Invalid JSON returned:\n{text}",scratchpad)

            action = decision.get("action")

            if action == "final":
                return self.final_summary(user_query,scratchpad,thread_id,history),scratchpad

            if action == "tool":

                tool_name = decision["tool_name"]
                tool_input = decision["tool_input"]

                if tool_name not in self.tools:
                    scratchpad += (
                        f"\nTool {tool_name} does not exist.\n"
                    )
                    continue

                try:
                    result = self.tools[tool_name].invoke(
                        tool_input
                    )
                except Exception as e:
                    result = f"Tool Error: {e}"

                scratchpad += f"""
                Step {step+1}

                Tool Used:
                {tool_name}

                Tool Input:
                {tool_input}

                Tool Result:
                {result}
                """

        return ("Maximum reasoning steps exceeded.",scratchpad)