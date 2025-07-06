from fastapi import FastAPI
from routers import movie


app = FastAPI()

app.include_router(router=movie.router, tags=['movie'])
