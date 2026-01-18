from fastapi import FastAPI
from app.database import engine, Base
from app.routes import player, match

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Match Scheduler API")

app.include_router(player.router)
app.include_router(match.router)
