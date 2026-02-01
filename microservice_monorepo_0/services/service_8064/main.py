from fastapi import FastAPI

app = FastAPI(title="service_8064")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8064"}
