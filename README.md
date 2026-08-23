# 🔬 AI Research Assistant – Autonomous Web Research & Report Generation

An AI-powered research application that combines a **React.js frontend** with a **FastAPI + LangGraph backend** to research user questions, call external tools, process retrieved information, and generate structured research responses.

---

## 📖 Project Description

The **AI Research Assistant** allows users to enter a research topic or question through an interactive React interface.

The backend uses an agentic workflow built with:

* LangGraph
* LangChain
* Groq LLM
* Tavily Search
* Calculator Tool
* FastAPI
* Pydantic

The workflow can:

1. Receive a research question from the frontend.
2. Validate the request using Pydantic.
3. Pass the question to a LangGraph research agent.
4. Determine whether an external tool is required.
5. Search the web using Tavily when current information is needed.
6. Perform mathematical calculations using the Calculator tool.
7. Return tool results to the research agent.
8. Summarize the collected information.
9. Generate a final research response.
10. Return the response through FastAPI to the React frontend.
11. Render the result as Markdown in the UI.

Unlike a traditional chatbot that depends only on information already available to an LLM, this system can dynamically gather information from the web and use retrieved information as context before producing its final response.

---

# ✨ Features

## 🎨 Frontend Features

* 🤖 AI-powered research interface
* 💬 Interactive React chat/research UI
* 🔍 Research question input
* 📝 Markdown response rendering
* 📚 GitHub Flavored Markdown support
* ⚡ Vite-powered development environment
* 🔄 API communication using Axios
* 🧩 Component-based React architecture
* 🎨 Custom CSS styling
* 🌐 REST API integration with FastAPI backend
* 📱 Structured message display
* 🔗 Source-oriented research workflow

## ⚙️ Backend Features

* 🤖 LLM-powered research assistant
* 🧠 LangGraph agent workflow
* 🔎 Real-time web search using Tavily
* 🧮 Calculator tool
* 🛠️ Tool calling
* 🔀 Conditional graph routing
* 🔁 Agent loop for multiple tool calls
* 📝 Automatic research summarization
* ⚡ FastAPI REST API
* 📋 Pydantic request/response validation
* 🪵 Application logging
* 🛡️ Error handling
* ❤️ Health-check endpoint
* 🔐 Environment-variable based configuration

---

# 🛠️ Technology Stack

## Frontend

| Technology       | Purpose                          |
| ---------------- | -------------------------------- |
| React.js         | Frontend UI                      |
| Vite             | Frontend build/development tool  |
| JavaScript       | Application logic                |
| CSS              | Styling                          |
| Axios            | REST API communication           |
| React Components | Modular UI architecture          |
| React Markdown   | Markdown response rendering      |
| Remark GFM       | GitHub Flavored Markdown support |

## Backend

| Technology    | Purpose                      |
| ------------- | ---------------------------- |
| Python        | Core programming language    |
| FastAPI       | REST API framework           |
| LangGraph     | Agent workflow orchestration |
| LangChain     | LLM and tool integration     |
| Groq          | LLM inference                |
| Tavily        | Web search                   |
| Pydantic      | Request/response validation  |
| Uvicorn       | ASGI server                  |
| Python Dotenv | Environment configuration    |
| Logging       | Application logging          |

## AI / Agentic AI Stack

* Generative AI
* Large Language Models (LLMs)
* Agentic AI
* LangGraph
* LangChain
* Groq LLM
* Tavily Web Search
* Tool Calling
* Web Research
* Webpage Information Retrieval
* Text Summarization
* Context-Aware Response Generation

---

# 🏗️ System Architecture

```text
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
                       /        \
                     YES         NO
                      │           │
                      ▼           ▼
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
```

---

# 🧰 Research Tools

The LangGraph research agent can use external tools when required.

```text
                    Research Agent
                         │
                ┌────────┴────────┐
                ▼                 ▼
          Tavily Search      Calculator
                │                 │
                └────────┬────────┘
                         ▼
                    Retrieved Data
                         │
                         ▼
                      Summarizer
                         │
                         ▼
                   Final Response
```

---

## 🔎 Tavily Search

[Tavily](https://tavily.com/) is used to retrieve current information from the web.

The research agent can decide when web search is necessary based on the user's question.

This allows the application to research topics that require up-to-date information rather than relying exclusively on the LLM's existing knowledge.

---

## 🧮 Calculator

The Calculator tool handles mathematical calculations.

### Example

```text
10 * 25
```

### Result

```text
250
```

The calculator can be invoked by the LangGraph agent when a question requires mathematical computation.

---

# 🔄 Complete Research Workflow

```text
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
```

---

# 🧠 LangGraph Workflow

The backend uses a `StateGraph` to manage the research workflow.

## Research State

```python
class ResearchState(TypedDict):
    messages: list
    research_data: str
    summary: str
```

The main workflow contains three major stages:

```text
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
```

---

## 1. Research Agent

The research agent receives the user's question and determines whether a tool is required.

```python
response = llm_with_tools.invoke(messages)
```

The LLM can decide to call:

* Tavily Search
* Calculator

---

## 2. Tool Node

LangGraph's `ToolNode` executes the tools requested by the LLM.

```python
tool_node = ToolNode(tools)
```

After execution, the tool result is returned to the research agent.

This creates an iterative agent workflow where the model can use external tools and then continue reasoning based on the returned information.

---

## 3. Summarizer

Once the research process is complete, the summarizer processes the collected information and generates the final response.

```python
response = llm.invoke(...)
```

The final response can contain:

* Main findings
* Important facts
* Key insights
* Tables
* Conclusions
* Research-based recommendations

---

# 🔀 Conditional Routing

The graph uses conditional routing to determine whether the agent should execute tools or move to summarization.

```python
builder.add_conditional_edges(
    "research_agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": "summarize"
    }
)
```

This creates an agent loop:

```text
                 Research Agent
                       │
                       ▼
                Tool required?
                  /       \
                YES        NO
                 │          │
                 ▼          ▼
               Tools     Summarize
                 │          │
                 ▼          ▼
          Research Agent  Final Answer
                 │
                 ▼
             Summarize
```

This allows the model to perform multiple tool calls before the final response is generated.

---

# 🎨 Frontend Architecture

The frontend is built using **React.js** and **Vite**.

```text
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
```

---

# 🧩 Main Frontend Components

### `Chatboat.jsx`

Main research/chat interface responsible for managing the research conversation and displaying AI responses.

### `ChatInput.jsx`

Provides the input interface through which users submit research questions.

### `Message.jsx`

Responsible for displaying individual user and AI messages.

### `App.jsx`

Root React application component.

### React Markdown

AI-generated research reports are rendered using Markdown.

GitHub Flavored Markdown is supported through `remark-gfm`.

---

# 🔌 API Integration

The React frontend communicates with the FastAPI backend through REST APIs.

## ❤️ Health Check

### Endpoint

```http
GET /health
```

### Example Response

```json
{
  "status": "healthy",
  "service": "AI Research Assistant"
}
```

---

## 🔬 Research Endpoint

### Endpoint

```http
POST /api/v1/research
```

### Request

```json
{
  "question": "give the sort info on llm?"
}
```

### Response

```json
{
  "success": true,
  "question": "give the sort info on llm?",
  "answer": "**1. Main Findings**\n\n| Area | What the data shows |\n|------|----------------------|\n| **Model landscape (2024‑2025)** | The market is split between a few **proprietary, high‑capacity models** (OpenAI GPT‑4o / GPT‑4‑Turbo, Anthropic Claude 3.5, Google Gemini Ultra) and a growing set of **open‑source, efficiency‑focused models** (Meta Llama 3, Mistral Mixtral 8×22B, Microsoft Phi‑3/Φ‑4, DeepSeek‑V3, NVIDIA Nemotron‑4, Fugaku‑LLM). |\n| **Size vs. efficiency** | While models still reach **hundreds of billions of parameters** (e.g., DeepSeek‑V3 671 B, Nemotron‑4 340 B), the most rapid performance gains now come from **Mixture‑of‑Experts (MoE) and sparsity** that deliver >100 B‑equivalent capability with far lower active compute per token. |\n| **Multimodality** | Text‑only dominance is ending. The top‑tier models now natively process **images, audio, video, and code** (Gemini Ultra, GPT‑4o, DeepSeek‑V3, Claude 3.5). |\n| **Licensing trends** | A clear drift toward **permissive licences** (Apache 2.0, MIT) for open models, enabling self‑hosting and fine‑tuning. Proprietary models remain dominant for commercial API services. |\n| **Performance benchmarks** | • **Llama 3‑70B** outperforms Gemini 1.5‑Pro and Claude 3 Sonnet on MMLU, HumanEval, GSM‑8K. <br>• **Mixtral 8×22B (MoE)** matches 70 B dense models on reasoning while using ~⅓ the compute. <br>• **Phi‑3‑14B** reaches ~90 % of GPT‑3.5 on code generation with a 2 GB footprint. |\n| **Adoption patterns** | Enterprises favor **API‑as‑a‑service** for the biggest models (OpenAI, Anthropic, Google). Teams with data‑privacy or cost constraints gravitate to **self‑hosted open‑source models** (Llama 3, Mixtral, Phi‑3, DeepSeek‑V3). |\n\n---\n\n**2. Important Facts**\n\n| Model | Release (2024‑2025) | Parameters | Training tokens | License / Availability |\n|-------|--------------------|------------|-----------------|------------------------|\n| **GPT‑4o** (OpenAI) | 2024 (Turbo) / 2024‑2025 (o) | >175 B (exact undisclosed) | >10 T | Commercial API (Microsoft Azure) |\n| **Claude 3.5** (Anthropic) | Jun 2024 | Proprietary | Proprietary | Commercial API |\n| **Gemini Ultra** (Google) | Feb 2024 | Proprietary (multimodal) | Proprietary | Vertex AI API |\n| **Llama 3** (Meta) | Apr 2024 | 8 B & 70 B | 4‑10 T | Apache 2.0 (open‑source) |\n| **Mixtral 8×22B** (Mistral AI) | Apr 2024 | 141 B effective (MoE) | Unknown | Apache 2.0 |\n| **Phi‑3** (Microsoft) | Apr 2024 | 14 B | 4.8 T | MIT |\n| **Phi‑4** (Microsoft) | Dec 2024 | 14 B | 9.8 T | MIT |\n| **DeepSeek‑V3** | Dec 2024 (original), MIT‑re‑licensed Mar 2025 | 671 B | 14.8 T | MIT (as DeepSeek‑V3‑0324) |\n| **Nemotron‑4** (NVIDIA) | Jun 2024 | 340 B | 9 T | NVIDIA Open Model (restricted) |\n| **Qwen2** (Alibaba) | Jun 2024 | Up to 72 B | 3 T | Various (mostly open) |\n| **Fugaku‑LLM** (Fujitsu et al.) | May 2024 | 13 B | 380 B | Fugaku‑LLM Terms of Use (CPU‑only) |\n| **OLMo 2** (Allen Institute) | Nov 2024 | 32 B | 6.6 T | Apache 2.0 |\n| **Granite Code Models** (IBM) | May 2024 | Unknown | Unknown | Apache 2.0 |\n\n*Training compute highlights*: DeepSeek‑V3 used **2.788 M GPU‑hours on H800s**; Nemotron‑4 trained on **6 144 H100 GPUs** for one epoch; Fugaku‑LLM was trained **CPU‑only** on 13 824 Fugaku nodes.\n\n---\n\n**3. Key Insights**\n\n1. **Efficiency is now the primary competitive edge** – MoE architectures (Mixtral, Gemini‑MoE) and aggressive quantization allow “large‑ish” performance at a fraction of the inference cost, making them attractive for on‑prem deployment.\n\n2. **Multimodal capability is a baseline requirement** for the newest flagship models. Applications that need image, audio, or video understanding should look first at Gemini Ultra, GPT‑4o, or DeepSeek‑V3.\n\n3. **Open‑source models have reached parity on many standard benchmarks** (e.g., Llama 3‑70B beating Gemini 1.5‑Pro). This reduces the barrier for organizations that need transparency, custom fine‑tuning, or avoidance of vendor lock‑in.\n\n4. **Licensing choices drive adoption strategy** – permissive licences (Apache 2.0, MIT) enable self‑hosting, fine‑tuning, and redistribution, while proprietary licences restrict usage to cloud APIs but often include built‑in safety layers.\n\n5. **Specialized domain models are proliferating** (code‑focused Granite, scientific OLMo 2, etc.). Fine‑tuning a general‑purpose open model on domain data can be more cost‑effective than licensing a specialized proprietary model.\n\n6. **Regulatory and sustainability pressures are shaping development** – models like Fugaku‑LLM showcase “green” training (CPU‑only), and many vendors are adding built‑in content‑filtering and provenance tracking to meet upcoming EU AI Act and US AI Bill of Rights requirements.\n\n7. **Deployment patterns** –  \n   * **API‑first** for rapid time‑to‑value and access to the absolute latest capabilities (GPT‑4o, Claude 3.5, Gemini Ultra).  \n   * **Self‑hosted open models** for data‑privacy, cost control, and custom alignment (Llama 3, Mixtral, Phi‑3, DeepSeek‑V3).  \n   * **Hybrid** – use an open base model, fine‑tune on proprietary data, and expose via an internal API.\n\n---\n\n**4. Conclusion**\n\nThe 2024‑2025 LLM ecosystem is moving from a **“bigger is better”** mindset to a **“smarter, cheaper, multimodal”** paradigm. While the most powerful proprietary models (GPT‑4o, Claude 3.5, Gemini Ultra) still dominate headline performance, open‑source alternatives such as **Llama 3, Mixtral, Phi‑3, and DeepSeek‑V3** now deliver comparable results on core benchmarks with far lower inference cost and full control over licensing and data.\n\nFor organizations deciding which LLM to adopt, the decision matrix should weigh:\n\n| Decision factor | Recommended option |\n|-----------------|--------------------|\n| **Maximum performance, no cost constraint** | GPT‑4o / Claude 3.5 / Gemini Ultra (API) |\n| **Need for multimodal input (text + image + audio)** | GPT‑4o, Gemini Ultra, DeepSeek‑V3 |\n| **Budget‑sensitive, on‑prem or private‑cloud** | Llama 3 (70 B), Mixtral 8×22B, Phi‑3 (14 B) |\n| **Desire for permissive licence & custom fine‑tuning** | Llama 3, Mixtral, Phi‑3, DeepSeek‑V3 |\n| **Domain‑specific tasks (code, scientific, legal)** | Use a specialized open model (Granite‑Code, OLMo 2) or fine‑tune a general open model on domain data. |\n| **Sustainability / regulatory compliance** | Consider CPU‑only trained models (Fugaku‑LLM) or models with built‑in safety filters; monitor emerging AI‑law requirements. |\n\nIn practice, many enterprises will adopt a **hybrid approach**: leverage a proprietary API for cutting‑edge multimodal features while running an open‑source, efficiently‑scaled model for internal workloads, fine‑tuned to their data and aligned to their safety policies. This balances performance, cost, control, and compliance as the LLM field continues to evolve toward **efficient, multimodal, and responsibly‑engineered AI**."

}
```

The generated answer can include:

* Main findings
* Important facts
* Key insights
* Tables
* Conclusions
* Research-based recommendations

---

# 📁 Complete Project Structure

```text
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
```

---

# 📥 Installation

## 1. Clone Repository

```bash
git clone https://github.com/Sachin6389/AI-Research-Agent.git
cd AI-Research-Agent
```

---

# ⚙️ Backend Setup

Navigate to the backend directory:

```bash
cd Backend
```

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

### Activate Virtual Environment

```bash
.venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Backend Environment Variables

Create a `.env` file inside the `Backend` directory.

```env
GROQ_API_KEY=
TAVILY_API_KEY=

APP_NAME=AI Research Assistant
DEBUG=False
MODEL_NAME=
CORS_ORIGINS=
```





---

# 🚀 Run Backend

From the `Backend` directory:

```bash
uvicorn app.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

---

# ⚙️ Frontend Setup

Open another terminal.

Navigate to the frontend:

```bash
cd Frontend
```

Install packages:

```bash
npm install
```

Create:

```text
Frontend/.env
```

Add:

```env
VITE_BACKEND_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

The frontend will run at:

```text
http://localhost:5173
```

---

# 🧪 Example Questions

You can test the assistant with questions such as:

```text
What are the latest applications of RAG?
```

```text
How does agentic AI differ from traditional RAG?
```

```text
What are the benefits of using LangGraph for AI agents?
```

```text
What are the current trends in generative AI?
```

```text
Calculate the compound interest on 10000 at 8% for 5 years.
```

---

# 💬 Example Research Flow

### User Query

```text
multiply 2 and 9
```

### Processing

```text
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
```

### Final Response

```text
18
```

The generated response is returned to the frontend and rendered using the React Markdown interface.

---

# 🪵 Logging

The backend uses Python's built-in `logging` module.

Example:

```python
logger = logging.getLogger(__name__)
```

Logging is configured using:

```python
logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(name)s | "
        "%(message)s"
    )
)
```

## Example Logs

```text
2026-08-24 00:02:49,791 | INFO | app.Apiroute.routes | Research request received

2026-08-24 00:02:49,792 | INFO | app.Apiroute.routes | Question: give the sort info on llm

2026-08-24 00:02:49,793 | INFO | app.graph.graph | Research Agent started

2026-08-24 00:02:50,793 | INFO | httpx | HTTP Request: POST https://api.groq.com/openai/v1/chat/completions "HTTP/1.1 200 OK"
```

---

# 🛡️ Error Handling

Unexpected errors are caught and logged on the backend while a safe error message is returned to the client.

### Example API Response

```json
{
  "detail": "Internal research error"
}
```

This prevents internal implementation details from being exposed through the API while allowing developers to inspect the actual error through backend logs.

---

# 🎯 Use Cases

The AI Research Agent can be used for:

* 📚 Academic research
* 🧑‍💻 Technical research
* 📰 Latest technology research
* 🤖 AI/ML research
* 📊 Market research
* 🔎 Topic exploration
* 📝 Research report generation
* 🌐 Web-based information gathering
* 📖 Learning and knowledge discovery
* 🧠 Agentic AI experimentation
* 🛠️ Tool-calling demonstrations

---

# 🎓 Learning Objectives

This project demonstrates how to build an agentic AI application using **LangGraph and FastAPI**.

You will learn:

* How LangGraph works
* State management
* Nodes and edges
* Conditional routing
* Tool calling
* Agent loops
* LLM integration
* Tavily web search integration
* FastAPI integration
* Pydantic validation
* REST API design
* Logging
* Exception handling
* Environment configuration
* React frontend integration
* Markdown-based AI response rendering
* Foundations for RAG and production agent systems

---

# 🚀 Future Improvements

Potential improvements for the project include:

* 🧠 Persistent conversation memory
* 📡 Streaming LLM responses
* 🛠️ Additional research tools
* 🔎 Multiple search providers
* 🔗 Source citations and references
* 🔐 Authentication and user management
* 📚 Research history
* 🗄️ PostgreSQL/database integration
* ⚡ Redis caching
* 🔄 Background research jobs
* 🐳 Docker deployment
* 📊 Production monitoring
* 🧪 Automated testing
* 🔄 CI/CD pipeline
* ☁️ Cloud deployment

---

# 📌 Project Highlights

This project combines a modern frontend with an agentic AI backend:

```text
React.js + Vite
       │
       ▼
     Axios
       │
       ▼
    FastAPI
       │
       ▼
   LangGraph
       │
       ├── Groq LLM
       ├── Tavily Search
       └── Calculator
       │
       ▼
   Summarization
       │
       ▼
 Structured Research Response
```

The result is an **autonomous AI research system** capable of deciding when it needs external tools, gathering information, processing the retrieved context, and generating a structured response for the user.

---

# 👨‍💻 Author

**Sachin Gond**

* GitHub: [Sachin6389](https://github.com/Sachin6389)
* Portfolio: [Sachin Gond Portfolio](https://sachingondportfolio-zeta.vercel.app/)
* LinkedIn: [Sachin Gond](https://www.linkedin.com/in/sachin-buildnex/)

---

# ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Built with ❤️ using React, FastAPI, LangGraph, LangChain, Groq, and Tavily.**
