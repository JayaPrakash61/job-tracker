from schemas import JobApplication
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Job tracker is running"}
@app.post("/applications/preview")
def preview_application(application: JobApplication):
    return application