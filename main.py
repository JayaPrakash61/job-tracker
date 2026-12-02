from fastapi import FastAPI
from schemas import JobApplication, JobApplicationOut

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Job tracker is running"}


applications = []
next_id = 1


@app.post("/applications", response_model=JobApplicationOut, status_code=201)
def create_application(application: JobApplication):
    global next_id
    record = {"id": next_id, **application.model_dump()}
    applications.append(record)
    next_id += 1
    return record


@app.get("/applications", response_model=list[JobApplicationOut])
def list_applications():
    return applications