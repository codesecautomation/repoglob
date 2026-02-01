from fastapi import FastAPI

app = FastAPI(title="service_8323")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8323"}
