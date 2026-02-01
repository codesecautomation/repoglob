from fastapi import FastAPI

app = FastAPI(title="service_8050")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8050"}
