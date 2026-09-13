import uvicorn
from settings.configs import app


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=443, reload=True)
