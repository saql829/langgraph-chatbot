# main.py

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from langgraph_chain import graph

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to frontend domain in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    messages = data.get("messages", [])  # ✅ full history received from frontend

    response = ""
    for event in graph.stream({"messages": messages}):  # ✅ pass context
        for value in event.values():
            response = value["messages"].content
    return {"response": response}
