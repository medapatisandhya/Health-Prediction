from sqlalchemy.orm import Session
import models
import schemas
from health_api import generate_health_prediction


def create_patient(db: Session, patient: schemas.PatientCreate):
    prediction = generate_health_prediction(
        patient.glucose,
        patient.haemoglobin,
        patient.cholesterol
    )

    db_patient = models.Patient(
        full_name=patient.full_name,
        dob=patient.dob,
        email=patient.email,
        glucose=patient.glucose,
        haemoglobin=patient.haemoglobin,
        cholesterol=patient.cholesterol,
        remarks=prediction
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient


def get_patients(db: Session):
    return db.query(models.Patient).all()


def update_patient(db: Session, patient_id: int, patient: schemas.PatientCreate):
    db_patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first()

    if not db_patient:
        return None

    db_patient.full_name = patient.full_name
    db_patient.dob = patient.dob
    db_patient.email = patient.email
    db_patient.glucose = patient.glucose
    db_patient.haemoglobin = patient.haemoglobin
    db_patient.cholesterol = patient.cholesterol

    db_patient.remarks = generate_health_prediction(
        patient.glucose,
        patient.haemoglobin,
        patient.cholesterol
    )

    db.commit()
    db.refresh(db_patient)

    return db_patient


def delete_patient(db: Session, patient_id: int):
    db_patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first()

    if db_patient:
        db.delete(db_patient)
        db.commit()

    return db_patient