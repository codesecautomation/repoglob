from fastapi import FastAPI

app = FastAPI(title="service_6783")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6783"}
