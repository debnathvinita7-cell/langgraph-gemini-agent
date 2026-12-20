<div align="center">

# 🤖 LangGraph Gemini Agent

**A simple AI agent built with LangGraph and Google Gemini, right in your terminal.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1C3C3C)
![LangChain](https://img.shields.io/badge/LangChain-Google%20GenAI-2E8B57)
![Gemini](https://img.shields.io/badge/Google-Gemini%20API-4285F4?logo=google&logoColor=white)

</div>

---

## 📖 About

This project is a beginner-friendly **AI agent** powered by **LangGraph** and **Google Gemini**. You type a question in the terminal, the agent sends it to Gemini through a LangGraph workflow, and prints the answer back.

## ✨ Features

- 🧠 Powered by Google Gemini via `langchain-google-genai`
- 🔀 Workflow built with LangGraph `StateGraph`
- ⌨️ Ask any question directly from the terminal
- 🔐 API key stored safely in a `.env` file

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Programming language |
| LangGraph | Agent workflow / state management |
| LangChain | LLM framework |
| Google Gemini API | Language model |
| python-dotenv | Load environment variables |

## 🧩 How It Works

```
        ┌───────┐      ┌────────────┐      ┌─────┐
        │ START │ ───► │ ask_gemini │ ───► │ END │
        └───────┘      └────────────┘      └─────┘
```

1. The user's question is stored in the graph `State`
2. The `ask_gemini` node sends the question to Gemini
3. The answer is saved back into the state and printed in the terminal

## 📁 Project Structure

```
langgraph-gemini-agent/
├── main.py            # Agent code
├── requirements.txt   # Dependencies
├── .env.example       # Example environment file
├── .gitignore         # Ignored files (venv, .env)
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/debnathvinita7-cell/langgraph-gemini-agent.git
cd langgraph-gemini-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

> On macOS/Linux use: `source venv/bin/activate`

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file in the project folder:

```
GEMINI_API_KEY=your_api_key_here
```

You can get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).

## ▶️ Usage

```bash
python main.py
```

Type your question when prompted:

```
Enter your question: Tell me 5 hooks for a video about a skincare brand

Agent is thinking...

==============================
AI AGENT RESPONSE
==============================

1. ...
2. ...
```

## 🔮 Future Improvements

- [ ] Add chat memory for multi-turn conversations
- [ ] Add tools (web search, calculator)
- [ ] Build a simple web UI with Streamlit

## 🤝 Contributing

Suggestions and improvements are welcome. Feel free to open an issue or submit a pull request.

## 👩‍💻 Author

Made by [debnathvinita7-cell](https://github.com/debnathvinita7-cell)

---

<div align="center">⭐ If you found this helpful, give it a star!</div>
