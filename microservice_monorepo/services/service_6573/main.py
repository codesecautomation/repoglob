from fastapi import FastAPI

app = FastAPI(title="service_6573")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6573"}
