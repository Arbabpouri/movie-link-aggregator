from fastapi import FastAPI
from routers import movie


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

app.include_router(router=movie.router, tags=['movie'])
