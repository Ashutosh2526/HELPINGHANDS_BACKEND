from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.volunteer import VolunteerCreate, VolunteerResponse
from app.models.volunteer import Volunteer
from app.database import get_db

router = APIRouter(prefix="/volunteers", tags=["Volunteers"])


#CREATE
@router.post("/", response_model=VolunteerResponse)
def create_volunteer(volunteer: VolunteerCreate, db: Session = Depends(get_db)):

    new_volunteer = Volunteer(
        name=volunteer.name,
        email=volunteer.email,
        phone=volunteer.phone,
        skills=volunteer.skills,
        experience=volunteer.experience
    )

    db.add(new_volunteer)
    db.commit()
    db.refresh(new_volunteer)

    return new_volunteer


#GET ALL
@router.get("/", response_model=list[VolunteerResponse])
def get_all_volunteers(db: Session = Depends(get_db)):

    return db.query(Volunteer).all()


#GET BY ID
@router.get("/{volunteer_id}", response_model=VolunteerResponse)
def get_volunteer(volunteer_id: int, db: Session = Depends(get_db)):

    volunteer = db.query(Volunteer).filter(Volunteer.id == volunteer_id).first()

    if not volunteer:
        raise HTTPException(status_code=404, detail="Volunteer not found")

    return volunteer


#UPDATE
@router.put("/{volunteer_id}", response_model=VolunteerResponse)
def update_volunteer(
    volunteer_id: int,
    updated_data: VolunteerCreate,
    db: Session = Depends(get_db)
):

    volunteer = db.query(Volunteer).filter(Volunteer.id == volunteer_id).first()

    if not volunteer:
        raise HTTPException(status_code=404, detail="Volunteer not found")

    volunteer.name = updated_data.name
    volunteer.email = updated_data.email
    volunteer.phone = updated_data.phone
    volunteer.skills = updated_data.skills
    volunteer.experience = updated_data.experience

    db.commit()
    db.refresh(volunteer)

    return volunteer


# DELETE 
@router.delete("/{volunteer_id}")
def delete_volunteer(volunteer_id: int, db: Session = Depends(get_db)):

    volunteer = db.query(Volunteer).filter(Volunteer.id == volunteer_id).first()

    if not volunteer:
        raise HTTPException(status_code=404, detail="Volunteer not found")

    db.delete(volunteer)
    db.commit()

    return {"message": "Volunteer deleted successfully"}