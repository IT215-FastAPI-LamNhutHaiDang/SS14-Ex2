from pydantic import BaseModel, Field, EmailStr, ConfigDict


class StudentCreate(BaseModel):
    full_name: str = Field(
        min_length=1,
        max_length=100
    )

    email: EmailStr

    major: str = Field(
        min_length=1,
        max_length=100
    )

    gpa: float = Field(
        ge=0,
        le=4
    )


class StudentUpdate(BaseModel):
    full_name: str = Field(
        min_length=1,
        max_length=100
    )

    email: EmailStr

    major: str = Field(
        min_length=1,
        max_length=100
    )

    gpa: float = Field(
        ge=0,
        le=4
    )


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    major: str
    gpa: float

    model_config = ConfigDict(
        from_attributes=True
    )