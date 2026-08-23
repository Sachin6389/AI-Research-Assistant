🔬 AI Research Agent – Autonomous Web Research & Report Generation

An AI-powered research application that combines a React.js frontend with a FastAPI + LangGraph backend to research user questions, call external tools, process retrieved information, and generate structured research responses.

📖 Project Description

The AI Research Assistant allows users to enter a research topic or question through an interactive React interface.

The backend uses an agentic workflow built with:

LangGraph
LangChain
Groq LLM
Tavily Search
Calculator Tool
FastAPI
Pydantic

The workflow can:

Receive a research question from the frontend.
Validate the request using Pydantic.
Pass the question to a LangGraph research agent.
Determine whether an external tool is required.
Search the web using Tavily when current information is needed.
Perform mathematical calculations using the Calculator tool.
Return tool results to the research agent.
Summarize the collected information.
Generate a final research response.
Return the response through FastAPI to the React frontend.
Render the result as Markdown in the UI.

Unlike a traditional chatbot that depends only on information already available to an LLM, this system can dynamically gather information from the web and use retrieved information as context before producing its final response.

✨ Features
Frontend Features
🤖 AI-powered research interface
💬 Interactive React chat/research UI
🔍 Research question input
📝 Markdown response rendering
📚 GitHub Flavored Markdown support
⚡ Vite-powered development environment
🔄 API communication using Axios
🧩 Component-based React architecture
🎨 Custom CSS styling
🌐 REST API integration with FastAPI backend
📱 Structured message display
🔗 Source-oriented research workflow
Backend Features
🤖 LLM-powered research assistant
🧠 LangGraph agent workflow
🔎 Real-time web search using Tavily
🧮 Calculator tool
🛠️ Tool calling
🔀 Conditional graph routing
🔁 Agent loop for multiple tool calls
📝 Automatic research summarization
⚡ FastAPI REST API
📋 Pydantic request/response validation
🪵 Application logging
🛡️ Error handling
❤️ Health-check endpoint
🔐 Environment-variable based configuration
🛠️ Technology Stack
Frontend
Technology	Purpose
React.js	Frontend UI
Vite	Frontend build/development tool
JavaScript	Application logic
CSS	Styling
Axios	REST API communication
React Components	Modular UI architecture
React Markdown	Markdown response rendering
Remark GFM	GitHub Flavored Markdown support
Backend
Technology	Purpose
Python	Core programming language
FastAPI	REST API framework
LangGraph	Agent workflow orchestration
LangChain	LLM and tool integration
Groq	LLM inference
Tavily	Web search
Pydantic	Request/response validation
Uvicorn	ASGI server
Python Dotenv	Environment configuration
Logging	Application logging
AI / Agentic AI Stack
Generative AI
Large Language Models (LLMs)
Agentic AI
LangGraph
LangChain
Groq LLM
Tavily Web Search
Tool Calling
Web Research
Webpage Information Retrieval
Text Summarization
Context-Aware Response Generation
🏗️ System Architecture
                     User
                       │
                       ▼
               ┌─────────────────┐
               │  React Frontend │
               │     + Vite      │
               └────────┬────────┘
                        │
                        │ Axios
                        ▼
               ┌─────────────────┐
               │     FastAPI     │
               │    REST API     │
               └────────┬────────┘
                        │
                        ▼
               ┌─────────────────┐
               │ Research Agent  │
               │    LangGraph    │
               └────────┬────────┘
                        │
                  Tool required?
                     /       \
                   YES        NO
                    │          │
                    ▼          ▼
            ┌────────────┐  ┌─────────────┐
            │  ToolNode  │  │ Summarizer  │
            └─────┬──────┘  └──────┬──────┘
                  │                │
                  │                ▼
                  └──────► Research Agent
                                  │
                                  ▼
                             Final Answer
                                  │
                                  ▼
                               FastAPI
                                  │
                                  ▼
                           React Frontend
                                  │
                                  ▼
                                User
🧰 Research Tools

The LangGraph research agent can use external tools when required.

                      Research Agent
                           │
                 ┌─────────┴─────────┐
                 ▼                   ▼
           Tavily Search        Calculator
                 │                   │
                 └─────────┬─────────┘
                           ▼
                      Retrieved Data
                           │
                           ▼
                        Summarizer
                           │
                           ▼
                     Final Response
🔎 Tavily Search

Tavily is used to retrieve current information from the web.

The research agent can decide when web search is necessary.

🧮 Calculator

The Calculator tool handles mathematical calculations.

Example:

10 * 25

Result:

250
🔄 Complete Research Workflow
User Research Question
        │
        ▼
React Frontend
        │
        ▼
Axios Request
        │
        ▼
FastAPI
        │
        ▼
Pydantic Validation
        │
        ▼
LangGraph State
        │
        ▼
Research Agent
        │
        ├───────────────┐
        │               │
        ▼               ▼
 Tavily Search      Calculator
        │               │
        └───────┬───────┘
                ▼
         Research Agent
                │
                ▼
            Summarizer
                │
                ▼
          Final Answer
                │
                ▼
             FastAPI
                │
                ▼
         React Frontend
                │
                ▼
              User
🧠 LangGraph Workflow

The backend uses a StateGraph to manage the research workflow.

The research state contains:

class ResearchState(TypedDict):
    messages: list
    research_data: str
    summary: str

The main workflow contains three major stages:

START
  │
  ▼
Research Agent
  │
  ▼
Tools
  │
  ▼
Research Agent
  │
  ▼
Summarize
  │
  ▼
END
1. Research Agent

The research agent receives the user's question and determines whether a tool is required.

response = llm_with_tools.invoke(messages)

The LLM can decide to call:

Tavily Search
Calculator
2. Tool Node

LangGraph's ToolNode executes the tools requested by the LLM.

tool_node = ToolNode(tools)

After execution, the tool result is returned to the research agent.

3. Summarizer

Once research is complete, the summarizer processes the collected information and generates the final response.

response = llm.invoke(...)
🔀 Conditional Routing

The graph uses conditional routing to determine whether the agent should execute tools or move to summarization.

builder.add_conditional_edges(
    "research_agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": "summarize"
    }
)

This creates an agent loop:

Research Agent
      │
      ├── Tool required
      │        │
      │        ▼
      │      Tools
      │        │
      │        ▼
      └── Research Agent
               │
               ▼
           Summarizer

This allows the model to perform multiple tool calls before the final response is generated.

🎨 Frontend Architecture

The frontend is built using React.js and Vite.

Frontend/
│
├── src/
│   ├── assets/
│   │
│   ├── Components/
│   │   ├── Chatboat.jsx
│   │   ├── ChatInput.jsx
│   │   └── Message.jsx
│   │
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
│
├── .env
├── public/
├── package.json
├── package-lock.json
├── vite.config.js
└── .gitignore
Main Frontend Components
Chatboat.jsx

Main research/chat interface responsible for managing the research conversation and displaying responses.

ChatInput.jsx

Provides the input interface through which users submit research questions.

Message.jsx

Responsible for displaying individual user and AI messages.

App.jsx

Root React application component.

React Markdown

AI-generated research reports can be rendered as Markdown.

🔌 API Integration

The React frontend communicates with the FastAPI backend through REST APIs.

Health Check
GET /health

Example response:

{
  "status": "healthy",
  "service": "AI Research Assistant"
}
Research Endpoint
POST /api/v1/research

Request:

{
  "question": "give the sort info on llm?"
}

Response:

{
  "success": true,
  "question": "give the sort info on llm?",
  "answer": "Generated research response..."
}

The answer contains the generated research report and can include:

Main findings
Important facts
Key insights
Tables
Conclusions
Research-based recommendations
📁 Complete Project Structure
AI-Research-Agent/
│
├── Backend/
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── configuration.py
│   │   ├── logging_configuration.py
│   │
│   │   ├── Apiroute/
│   │   │   └── routes.py
│   │
│   │   ├── Groq/
│   │   │   └── llm.py
│   │
│   │   ├── Prompts/
│   │   │   ├── Summaries_prompt.py
│   │   │   └── system_prompt.py
│   │
│   │   ├── schemas/
│   │   │   └── schema.py
│   │
│   │   ├── graph/
│   │   │   ├── state.py
│   │   │   └── graph.py
│   │
│   │   └── Tools/
│   │       └── tool.py
│   │
│   ├── .env
│   ├── envsample.txt
│   ├── .gitignore
│   └── requirements.txt
│
├── Frontend/
│   │
│   ├── src/
│   │   ├── assets/
│   │   │
│   │   ├── Components/
│   │   │   ├── Chatboat.jsx
│   │   │   ├── ChatInput.jsx
│   │   │   └── Message.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── public/
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   ├── .env
│   └── .gitignore
│
└── README.md
📥 Installation
1. Clone Repository
git clone https://github.com/Sachin6389/AI-Research-Agent.git
cd AI-Research-Agent
⚙️ Backend Setup

Navigate to the backend directory:

cd Backend
Create Virtual Environment
Windows
python -m venv .venv

Activate:

.venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
🔐 Backend Environment Variables

Create a .env file inside the backend directory.

GROQ_API_KEY=
TAVILY_API_KEY=

APP_NAME=AI Research Assistant
DEBUG=False
MODEL_NAME=
CORS_ORIGINS=

Never commit your .env file or API keys to GitHub.

🚀 Run Backend

From the backend directory:

uvicorn app.main:app --reload

The backend will run at:

http://127.0.0.1:8000
⚙️ Frontend Setup

Open another terminal.

Navigate to the frontend:

cd Frontend

Install packages:

npm install

Create:

Frontend/.env

Add:

VITE_BACKEND_URL=http://127.0.0.1:8000

Start the development server:

npm run dev

The frontend will run at:

http://localhost:5173
🧪 Example Questions

You can test the assistant with questions such as:

What are the latest applications of RAG?
How does agentic AI differ from traditional RAG?
What are the benefits of using LangGraph for AI agents?
What are the current trends in generative AI?
Calculate the compound interest on 10000 at 8% for 5 years.
💬 Example Research Flow
User Query
multiply 2 and 9
Processing
React UI
   ↓
FastAPI
   ↓
Pydantic Validation
   ↓
LangGraph Research Agent
   ↓
Calculator Tool
   ↓
Retrieved Information
   ↓
Summarizer
   ↓
Final Research Response
Final Response

The generated response is returned to the frontend and rendered using the React Markdown interface.

🪵 Logging

The backend uses Python's built-in logging module.

Example:

logger = logging.getLogger(__name__)

Logging is configured using:

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(name)s | "
        "%(message)s"
    )
)

Example logs:

2026-08-24 00:02:49,791 | INFO | app.Apiroute.routes | Research request received

2026-08-24 00:02:49,792 | INFO | app.Apiroute.routes | Question: give the sort info on llm

2026-08-24 00:02:49,793 | INFO | app.graph.graph | Research Agent started

2026-08-24 00:02:50,793 | INFO | httpx | HTTP Request: POST https://api.groq.com/openai/v1/chat/completions "HTTP/1.1 200 OK"
🛡️ Error Handling

Unexpected errors are caught and logged on the backend while a safe error message is returned to the client.

Example API response:

{
  "detail": "Internal research error"
}

This prevents internal implementation details from being exposed through the API.

🎯 Use Cases

The AI Research Agent can be used for:

📚 Academic research
🧑‍💻 Technical research
📰 Latest technology research
🤖 AI/ML research
📊 Market research
🔎 Topic exploration
📝 Research report generation
🌐 Web-based information gathering
📖 Learning and knowledge discovery
🧠 Agentic AI experimentation
🛠️ Tool-calling demonstrations
🎓 Learning Objectives

This project demonstrates how to build an agentic AI application using LangGraph and FastAPI.

You will learn:

How LangGraph works
State management
Nodes and edges
Conditional routing
Tool calling
Agent loops
LLM integration
Tavily web search integration
FastAPI integration
Pydantic validation
REST API design
Logging
Exception handling
Environment configuration
React frontend integration
Markdown-based AI response rendering
Foundations for RAG and production agent systems
🚀 Future Improvements

Potential improvements for the project include:

Persistent conversation memory
Streaming LLM responses
More research tools
Multiple search providers
Source citations and references
Authentication and user management
Research history
PostgreSQL/database integration
Redis caching
Background research jobs
Docker deployment
Production monitoring
Automated testing
CI/CD pipeline
Cloud deployment
