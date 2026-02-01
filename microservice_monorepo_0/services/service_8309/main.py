from fastapi import FastAPI

app = FastAPI(title="service_8309")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8309"}
