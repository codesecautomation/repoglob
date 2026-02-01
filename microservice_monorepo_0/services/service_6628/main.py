from fastapi import FastAPI

app = FastAPI(title="service_6628")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6628"}
