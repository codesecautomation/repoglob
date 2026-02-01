from fastapi import FastAPI

app = FastAPI(title="service_6400")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6400"}
