from fastapi import FastAPI

app = FastAPI(title="service_8387")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8387"}
