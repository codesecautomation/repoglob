from fastapi import FastAPI

app = FastAPI(title="service_8997")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8997"}
