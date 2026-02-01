from fastapi import FastAPI

app = FastAPI(title="service_8203")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8203"}
