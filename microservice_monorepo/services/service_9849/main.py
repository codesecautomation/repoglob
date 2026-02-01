from fastapi import FastAPI

app = FastAPI(title="service_9849")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9849"}
