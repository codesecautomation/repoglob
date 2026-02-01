from fastapi import FastAPI

app = FastAPI(title="service_6016")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6016"}
