from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://192.168.1.8:5173",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from .database import Base, engine

from .routers import documents
from .routers import chat


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="AI RAG Chatbot",
    version="1.0.0"
)


app.include_router(
    documents.router
)

app.include_router(
    chat.router
)


@app.get("/")
def home():

    return {
        "message": "RAG backend running"
    }
