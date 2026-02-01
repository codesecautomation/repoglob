from fastapi import FastAPI

app = FastAPI(title="service_6305")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6305"}
