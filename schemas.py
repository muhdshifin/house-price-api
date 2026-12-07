
from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    house_size :float = Field(gt=0)
    no_of_rooms : float = Field(gt=0)

class PredictionOutput(BaseModel):
    house_price : float    