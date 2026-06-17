from pydantic import BaseModel

class VolunteerCreate(BaseModel):
    name: str
    email: str
    phone: str
    skills: str
    experience: str


class VolunteerResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    skills: str
    experience: str

    class Config:
        from_attributes = True