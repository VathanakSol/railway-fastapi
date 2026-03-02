from fastapi import FastAPI

app = FastAPI(
    title="My FastAPI Application",
    description="This is a sample FastAPI application.",
    version="1.0.0"
)

@app.get("/")
def hello_python():
    return {"message": "Hello, World!"}

@app.get("/welcome")
def welcome():
    return {"message": "Welcome to FastAPI!"}