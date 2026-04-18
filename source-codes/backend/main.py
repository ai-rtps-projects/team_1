import json, os, re, sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai

# Load ENV
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY missing", file=sys.stderr)
else:
    genai.configure(api_key=GEMINI_API_KEY)

# Load Knowledge Base
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "knowledge_base.json"), "r", encoding="utf-8") as f:
    KB = json.load(f)

app = FastAPI(title="AdityaMart Support API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"

class ChatResponse(BaseModel):
    reply: str
    source: str
    connect_human: bool = False


# Build context
def build_kb_context():
    context = f"Company: {KB['company_name']}\n\n"
    for cat in KB["categories"]:
        context += f"{cat['title']}:\n{cat['content']}\n\n"
    return context


# Extract Order ID
def extract_order_id(message):
    match = re.search(r'ORD\d+', message.upper())
    return match.group(0) if match else None


# Check order query
def is_order_query(msg):
    return "order" in msg.lower()


# Order reply
def get_order(order_id):
    orders = KB.get("mock_orders", {})
    if order_id in orders:
        o = orders[order_id]
        return ChatResponse(
            reply=f"Order {order_id}: {o['status']} | {o['item']}",
            source="order_lookup"
        )
    return ChatResponse(reply="Order not found", source="order_lookup")


# Gemini call
def call_gemini(msg):
    prompt = f"""
You are Aditi (customer support AI)

Knowledge Base:
{build_kb_context()}

User: {msg}
"""

    try:
        model = genai.GenerativeModel("gemini-2.5-flash-lite")
        res = model.generate_content(prompt)
        return ChatResponse(reply=res.text, source="gemini")
    except Exception as e:
        return ChatResponse(reply=str(e), source="error")


@app.post("/api/chat")
async def chat(req: ChatRequest):
    msg = req.message.strip()

    if not msg:
        return ChatResponse(reply="Empty message", source="system")

    oid = extract_order_id(msg)
    if oid:
        return get_order(oid)

    if is_order_query(msg):
        return ChatResponse(reply="Please provide Order ID (e.g. ORD001)", source="kb")

    return call_gemini(msg)


@app.get("/api/health")
async def health():
    return {"status": "ok"}
