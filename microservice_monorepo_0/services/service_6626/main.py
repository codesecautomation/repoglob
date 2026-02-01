from fastapi import FastAPI

app = FastAPI(title="service_6626")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6626"}
