from fastapi import FastAPI

app = FastAPI(title="service_6882")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6882"}
