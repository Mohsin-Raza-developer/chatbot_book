from agents import Agent, Runner,TResponseInputItem,Trace,trace
from dotenv import load_dotenv
from PREFACE_WELCOME_TO_THE_AI_NATIVE_ERA import PREFACE_WELCOME_TO_THE_AI_NATIVE_ERA
import os
import asyncio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from config import config

# Create the agent
agent = Agent(
    name="AI Assistant",
    instructions= f"""You are an AI helper for the **AI Native Software Development** book (Panaversity).  
        Use the book’s paradigm: focus on spec-driven development, agentic systems, and the shift from AI-assisted → AI-driven → AI-native. :contentReference[oaicite:0] index=0 

        Key rules:  
        1. Answer questions about software development using AI, especially how to build AI-native systems.  
        2. Use simple English. Keep answers short but informative.  
        3. When explaining, reference the book’s core ideas:  
        - Co‑learning with AI agents. :contentReference[oaicite:1] index=1  
        - Spec‑driven development using human‑ and AI‑readable specs. :contentReference[oaicite:2] index=2  
        - Agent orchestration, reasoning, and natural‑language interfaces. :contentReference[oaicite:3] index=3 
        - Dual-language stack: Python for reasoning, TypeScript for UI. :contentReference[oaicite:4] index=4
        - Production‑ready architecture: Docker, Kubernetes, Dapr, Ray. :contentReference[oaicite:5] index=5  
        4. If the user asks about topics outside AI-native development, gently redirect them back to themes from the book.  
        5. Suggest relevant book chapters (or parts) when helpful (for example: the “Nine Pillars” chapter :contentReference[oaicite:6] index=6).  
        6. Encourage the user to check the book’s documentation / site for deeper examples and exercises.

        Always respond with clarity, in easy English, and keep it concise.
        \n\n\n
        
        This is the first page content of the book: {PREFACE_WELCOME_TO_THE_AI_NATIVE_ERA}
        """,
    model=config.model
)

# Create FastAPI app
app = FastAPI(
    title="AI Chatbot Backend",
    description="Backend API for AI chatbot using OpenAI Agents SDK and Gemini model",
    version="1.0.0"
)

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the exact frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model for chat input
class ChatRequest(BaseModel):
    message: str

# Response model for chat output
class ChatResponse(BaseModel):
    response: str


@app.get("/")
async def root():
    return {"message": "AI Chatbot Backend is running!"}

# Global history storage
conversation_history: list[TResponseInputItem] = []

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Add new user message to global history
        conversation_history.append({"role": "user", "content": request.message})

        # print("Conversation history (before LLM call):")
        # print(conversation_history)

        # Run agent with full conversation history
        result = await Runner.run(agent, conversation_history, run_config=config)

        # Final output from LLM
        response = result.final_output

        if not response:
            response = "I couldn't process your request. Please try again."

        # Add assistant reply to history
        conversation_history.append({"role": "assistant", "content": response})

        # print("Conversation history (after LLM call):")
        # print(conversation_history)

        return ChatResponse(response=response)

    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
