from fastapi import FastAPI

app = FastAPI(title="service_5520")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5520"}
