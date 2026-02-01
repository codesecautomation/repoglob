from fastapi import FastAPI

app = FastAPI(title="service_8474")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8474"}
