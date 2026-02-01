from fastapi import FastAPI

app = FastAPI(title="service_8360")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8360"}
