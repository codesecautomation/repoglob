from fastapi import FastAPI

app = FastAPI(title="service_6043")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6043"}
