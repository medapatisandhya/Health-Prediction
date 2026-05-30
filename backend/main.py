from fastapi import FastAPI, Depends, HTTPException
import models
import schemas
import crud

from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Health Prediction API Running"}


@app.post("/patients", response_model=schemas.PatientResponse)
def create_patient(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)


@app.get("/patients")
def read_patients(db: Session = Depends(get_db)):
    return crud.get_patients(db)


@app.put("/patients/{patient_id}")
def update_patient(patient_id: int, patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    updated = crud.update_patient(db, patient_id, patient)

    if not updated:
        raise HTTPException(status_code=404, detail="Patient not found")

    return updated


@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_patient(db, patient_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Patient not found")

    return {"message": "Patient deleted successfully"}