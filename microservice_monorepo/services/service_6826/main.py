from fastapi import FastAPI

app = FastAPI(title="service_6826")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6826"}
