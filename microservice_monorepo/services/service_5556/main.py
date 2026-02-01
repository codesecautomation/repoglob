from fastapi import FastAPI

app = FastAPI(title="service_5556")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5556"}
