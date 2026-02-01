from fastapi import FastAPI

app = FastAPI(title="service_5334")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5334"}
