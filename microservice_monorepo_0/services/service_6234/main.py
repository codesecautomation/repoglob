from fastapi import FastAPI

app = FastAPI(title="service_6234")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6234"}
