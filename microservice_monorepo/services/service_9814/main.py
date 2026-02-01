from fastapi import FastAPI

app = FastAPI(title="service_9814")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9814"}
