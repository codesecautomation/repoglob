from fastapi import FastAPI

app = FastAPI(title="service_8030")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8030"}
