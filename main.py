from fastapi import FastAPI, HTTPException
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
def find_application(application_id: int):
    for item in applications:
        if item["id"] == application_id:
            return item
    return None


@app.get("/applications/{application_id}", response_model=JobApplicationOut)
def get_application(application_id: int):
    record = find_application(application_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return record


@app.put("/applications/{application_id}", response_model=JobApplicationOut)
def update_application(application_id: int, application: JobApplication):
    record = find_application(application_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Application not found")
    record.update(application.model_dump())
    return record


@app.delete("/applications/{application_id}", status_code=204)
def delete_application(application_id: int):
    record = find_application(application_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Application not found")
    applications.remove(record)