from fastapi import FastAPI

app = FastAPI(title="service_8407")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8407"}
