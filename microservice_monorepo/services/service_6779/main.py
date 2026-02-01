from fastapi import FastAPI

app = FastAPI(title="service_6779")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6779"}
