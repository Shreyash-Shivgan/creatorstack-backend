from pydantic import BaseModel

class AgencyCreate(BaseModel):
    name: str
