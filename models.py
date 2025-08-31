from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Schema for creating/inserting a new history record
class HistoryCreate(BaseModel):
    user_id: str                   
    image_url: str                 
    prediction: str                
    confidence: float              
    created_at: datetime = Field(default_factory=datetime.utcnow)   


# Schema for reading a history record (what API returns)
class HistoryResponse(HistoryCreate):
    id: str = Field(alias="_id")    
    class Config:
        orm_mode = True
        allow_population_by_field_name = True
