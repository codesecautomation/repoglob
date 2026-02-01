from fastapi import FastAPI

app = FastAPI(title="service_6487")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6487"}
