from fastapi import FastAPI
from app.routers import volunteers

from app.database import engine, Base
from app.models import user, volunteer, task

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HelpingHands Backend API")


@app.get("/")
def home():
    return {"message": "Welcome to HelpingHands Backend API"}


app.include_router(
    volunteers.router,
    tags=["Volunteers"]
)