from fastapi import FastAPI

app = FastAPI(title="service_7261")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7261"}
