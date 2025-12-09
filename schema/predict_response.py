from pydantic import BaseModel
from typing import Dict

class prediction_response(BaseModel):
    predicted_class: str
    confidence: float
    class_probabilities: Dict[str, float]
