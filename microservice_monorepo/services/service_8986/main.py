from fastapi import FastAPI

app = FastAPI(title="service_8986")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8986"}
