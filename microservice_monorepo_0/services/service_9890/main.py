from fastapi import FastAPI

app = FastAPI(title="service_9890")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9890"}
