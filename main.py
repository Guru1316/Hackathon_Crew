import os, json
from dotenv import load_dotenv
from groq import Groq
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

# ------------------- Setup -------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL") or "llama-3.1-70b-versatile"

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# ------------------- Core LLM Helpers -------------------
def call_llm(messages, max_tokens=800):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2,
        max_tokens=max_tokens
    )
    return resp.choices[0].message.content.strip()

def role_call(role_name, system_prompt, user_prompt, context=None):
    messages = [{"role": "system", "content": system_prompt}]
    if context:
        messages.append({"role": "system", "content": f"Context:\n{context}"})
    messages.append({"role": "user", "content": user_prompt})
    print(f"\n--- [{role_name}] running ...")
    return call_llm(messages)

# ------------------- Crew Roles -------------------
def researcher(problem_statement):
    system = "You are the Researcher. Gather background, key concepts, assumptions, risks, datasets, literature, links, APIs relevant to the problem statement."
    user = f"Problem: {problem_statement}\nProvide: (1) 6–10 bullet points of background; (2) 5 clarifying questions; (3) relevant technologies and APIs; (4) top 3 risks/unknowns."
    return role_call("Researcher", system, user)

def planner(research_text):
    system = "You are the Planner. Convert research notes into an actionable project plan with milestones, tasks, estimated complexity, and required artifacts."
    user = f"Research notes:\n{research_text}\nOutput JSON with: title, milestones [name, tasks[], est_hours], deliverables, minimal MVP scope."
    return role_call("Planner", system, user)

def coder(plan_json, ask_for="create a minimal prototype"):
    system = "You are the Coder. Translate plan tasks into code files and explanations. Provide file paths and file contents. Keep code minimal and runnable."
    user = f"Plan JSON:\n{plan_json}\nTask: {ask_for}\nReturn: a JSON list with keys 'path','content','why'."
    return role_call("Coder", system, user, context=plan_json)

def qa(code_bundle):
    system = "You are the QA. Inspect code bundle, find bugs, suggest tests and improvements, list quick fixes."
    user = f"Code bundle:\n{code_bundle}\nReturn: bullets for issues, tests to run, immediate fixes."
    return role_call("QA", system, user)

def summarizer(all_outputs):
    system = "You are the Summarizer. Create an executive summary for stakeholders: goal, approach, current status, next steps, what I need to provide."
    user = f"Materials:\n{all_outputs}\nReturn: a crisp summary with 5–6 paragraphs."
    return role_call("Summarizer", system, user)

# ------------------- Web Routes -------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "results": None})

@app.post("/run", response_class=HTMLResponse)
def run_problem(request: Request, problem: str = Form(...)):
    try:
        r = researcher(problem) or "⚠️ Researcher failed"
        p = planner(r) or "⚠️ Planner failed"
        c = coder(p, ask_for="implement the MVP endpoints and a README") or "⚠️ Coder failed"
        q = qa(c) or "⚠️ QA failed"
        all_text = "\n\n".join([r, p, c, q])
        s = summarizer(all_text) or "⚠️ Summarizer failed"

        results = {
            "problem": problem,
            "research": r,
            "plan": p,
            "code": c,
            "qa": q,
            "summary": s
        }
    except Exception as e:
        results = {"problem": problem, "error": str(e)}

    return templates.TemplateResponse("index.html", {"request": request, "results": results})
