from fastapi import FastAPI

app = FastAPI(title="service_5044")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5044"}
