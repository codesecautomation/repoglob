from fastapi import FastAPI

app = FastAPI(title="service_6040")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6040"}
