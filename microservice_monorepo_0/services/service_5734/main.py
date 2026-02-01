from fastapi import FastAPI

app = FastAPI(title="service_5734")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5734"}
