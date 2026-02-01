from fastapi import FastAPI

app = FastAPI(title="service_5309")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5309"}
