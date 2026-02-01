from fastapi import FastAPI

app = FastAPI(title="service_5885")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5885"}
