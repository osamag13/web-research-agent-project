# 🔍 Web Research Agent

An AI-powered research assistant that answers questions using real-time web search, built with Claude (Anthropic API) and Streamlit.

## 🚀 Live Demo

Try it here: [Web Research Agent](https://web-research-agent-project-9uupw6fmtbnoaebuzw9bad.streamlit.app/)

## ✨ Features

- **Real-time Web Search** — Uses Claude's built-in web search tool to fetch current, up-to-date information instead of relying on static training data.
- **Conversational Memory** — Remembers previous messages in the session, allowing natural follow-up questions.
- **Clean Chat Interface** — Built with Streamlit's chat components for a smooth, familiar chat experience.
- **Secure API Key Handling** — API keys are managed via environment variables and never exposed in the codebase.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| AI Model | Claude (Anthropic API) |
| Search Tool | Anthropic Web Search Tool (`web_search_20250305`) |
| UI Framework | Streamlit |
| Config Management | python-dotenv |
| Version Control | Git & GitHub |
| Deployment | Streamlit Community Cloud |

## 📸 Screenshot

![Web Research Agent Screenshot](screenshots/screenshot_1.png)
![Web Research Agent Screenshot](screenshots/screenshot_2.png)

## ⚙️ How It Works

1. User submits a question through the chat interface.
2. The question, along with the full conversation history, is sent to Claude via the Anthropic API.
3. Claude decides whether it needs current information — if so, it automatically triggers the web search tool.
4. The response (grounded in real-time search results when applicable) is displayed in the chat and saved to the session's memory for context in future turns.

## 🖥️ Run Locally

Clone the repository:

```bash
git clone https://github.com/osamag13/web-research-agent-project.git
cd web-research-agent-project
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Add your Anthropic API key:

Create a `.env` file in the root directory and add:

ANTHROPIC_API_KEY="YOUR_KEY"

Run the app:

```bash
streamlit run app.py
```

## 📚 What I Learned

- Integrating Claude's Agentic tool-use capabilities (web search) into a real application
- Managing conversational state in Streamlit using `session_state`
- Secure handling of API credentials using environment variables
- End-to-end deployment workflow: local development → version control → cloud deployment

## 📄 License

This project is open source and available for anyone to learn from and build upon.

---

Built by [Osama](https://github.com/osamag13) as part of an Agentic AI portfolio project.
