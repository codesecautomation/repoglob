from fastapi import FastAPI

app = FastAPI(title="service_6490")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6490"}
