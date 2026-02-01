from fastapi import FastAPI

app = FastAPI(title="service_9039")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9039"}
