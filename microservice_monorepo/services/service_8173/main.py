from fastapi import FastAPI

app = FastAPI(title="service_8173")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8173"}
