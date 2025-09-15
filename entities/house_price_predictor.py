from pydantic import BaseModel

class Inputs(BaseModel):
    size: int
    nb_rooms: int
    garden: int

class Prediction(BaseModel):
    y_pred: float