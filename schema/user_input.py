from pydantic import BaseModel, Field, field_validator

class items(BaseModel):
    person_age: float = Field(..., gt=0, le=120)
    person_income: float = Field(..., gt=0)
    person_home_ownership: str
    loan_intent: str
    loan_grade: str
    loan_amnt: float = Field(..., gt=0)
    loan_percent_income: float = Field(..., le=1)
    cb_person_default_on_file: str

    @field_validator("person_home_ownership", "loan_intent", "loan_grade", "cb_person_default_on_file")
    def to_upper(cls, v):
        return v.strip().upper()

    @field_validator("person_home_ownership")
    def validate_home(cls, v):
        allowed = {"MORTGAGE", "RENT", "OWN", "OTHER"}
        if v not in allowed:
            raise ValueError(f"person_home_ownership must be one of {allowed}")
        return v

    @field_validator("loan_intent")
    def validate_intent(cls, v):
        allowed = {"PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"}
        if v not in allowed:
            raise ValueError(f"loan_intent must be one of {allowed}")
        return v

    @field_validator("loan_grade")
    def validate_grade(cls, v):
        allowed = {"A", "B", "C", "D", "E", "F", "G"}
        if v not in allowed:
            raise ValueError(f"loan_grade must be one of {allowed}")
        return v

    @field_validator("cb_person_default_on_file")
    def validate_default(cls, v):
        allowed = {"Y", "N"}
        if v not in allowed:
            raise ValueError(f"cb_person_default_on_file must be 'Y' or 'N'")
        return v
