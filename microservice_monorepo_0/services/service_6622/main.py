from fastapi import FastAPI

app = FastAPI(title="service_6622")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6622"}
