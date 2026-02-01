from fastapi import FastAPI

app = FastAPI(title="service_6601")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6601"}
