# Agentic AI Crew (Groq + FastAPI)

## 🚨 Honest Disclaimer
This is an **experimental project** where we try to simulate an "Agentic AI Crew".  
But let’s be brutally honest:  

- ❌ It’s **NOT a real agentic multi-agent framework**.  
- ❌ It does **NOT have persistent memory, autonomous planning, or tool usage**.  
- ✅ What it *does* is: chain role-based LLM calls (Researcher, Planner, Coder, QA, Summarizer) using **Groq API**, and render the results in a simple **web dashboard**.  

So think of this as a **role-play wrapper around Groq models**, not a fully autonomous AI crew.  

---

## ⚡ Features
- **FastAPI** backend (serves API + templates).  
- **Jinja2** for HTML templating.  
- **Groq LLM API** for role-based responses.  
- Web UI where you input a problem statement and see outputs for:  
  - Research  
  - Planning  
  - QA feedback  
  - Summary  
- Dark mode toggle 🌙.  

---

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python)  
- **Templating:** Jinja2  
- **Frontend:** HTML, CSS, Vanilla JS  
- **LLM API:** Groq (e.g., LLaMA, Mixtral)  
- **Environment:** `venv` + `dotenv`  

---
