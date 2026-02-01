from fastapi import FastAPI

app = FastAPI(title="service_9650")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9650"}
