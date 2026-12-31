from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import users, notes

app = FastAPI()

app.include_router(users.router)
app.include_router(notes.router)


@app.get("/")
def home():
    return {"message": "Hello from Velvet Worm Python backend!"}


# Allow requests from the React development server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
