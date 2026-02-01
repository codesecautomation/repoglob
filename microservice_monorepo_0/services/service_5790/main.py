from fastapi import FastAPI

app = FastAPI(title="service_5790")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5790"}
