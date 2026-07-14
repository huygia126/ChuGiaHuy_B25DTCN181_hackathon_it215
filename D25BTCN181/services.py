from sqlalchemy.orm import Session
from schemas import *
from models import *
from fastapi import *


def get_all_appointment(db:Session):
    return db.query(Appointment).all()

def get_one_appointment(appointment_id: int,db:Session):
    return db.query(Appointment).filter(Appointment.id == appointment_id).first()

def get_appointment_from_status(db:Session,appointment_status:str):
    return db.query(Appointment).filter(Appointment.status == appointment_status).first()

def add_appointment(db:Session, appointment: create_appointment):
    new_appointment = (
        appointment.patient_name == Appointment.patient_name,
        appointment.doctor_name == Appointment.doctor_name,
        appointment.appointment_date == Appointment.appointment_date,
        appointment.status == Appointment.status
    )
    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    return new_appointment
 
def delete_appointment(db:Session,appointment_id:int):
    appointment_id = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment_id:
        raise HTTPException(404,"not found")
    