from fastapi import FastAPI

app = FastAPI(title="service_6921")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6921"}
