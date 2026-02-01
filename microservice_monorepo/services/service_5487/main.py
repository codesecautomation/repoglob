from fastapi import FastAPI

app = FastAPI(title="service_5487")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5487"}
