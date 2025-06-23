from fastapi import FastAPI
from .database import engine, Base
from .routes import snippet, user, generate, search

# Add CORS middleware
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(snippet.router)
app.include_router(user.router)
app.include_router(generate.router)
app.include_router(search.router)

