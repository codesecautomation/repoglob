from fastapi import FastAPI

app = FastAPI(title="service_9707")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9707"}
