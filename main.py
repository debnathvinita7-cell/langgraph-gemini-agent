import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

# Load .env
load_dotenv()

# Create Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    disable_streaming=True
)

# State
class State(TypedDict):
    question: str
    answer: str

# Agent Node
def ask_gemini(state: State):
    print("Agent is thinking...")

    response = llm.invoke(state["question"])

    return {
        "answer": response.content
    }

# Create LangGraph
graph = StateGraph(State)

# Add node
graph.add_node("ask_gemini", ask_gemini)

# Connect nodes
graph.add_edge(START, "ask_gemini")
graph.add_edge("ask_gemini", END)

# Compile
app = graph.compile()

# Run Agent (user terminal-e question likhbe)
user_question = input("Enter your question: ")

result = app.invoke({
    "question": user_question,
    "answer": ""
})

# Show answer
print("\n==============================")
print("AI AGENT RESPONSE")
print("==============================\n")

print(result["answer"])