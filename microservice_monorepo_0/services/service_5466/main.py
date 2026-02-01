from fastapi import FastAPI

app = FastAPI(title="service_5466")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5466"}
