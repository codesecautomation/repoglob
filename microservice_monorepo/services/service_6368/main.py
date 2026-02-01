from fastapi import FastAPI

app = FastAPI(title="service_6368")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6368"}
