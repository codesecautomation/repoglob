from fastapi import FastAPI

app = FastAPI(title="service_6192")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6192"}
