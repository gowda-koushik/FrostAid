

from pydantic import BaseModel, Field
from typing import Literal


class EmergencyRequest(BaseModel):

    area: str = Field(
        min_length=2,
        max_length=100,
        description="Area or locality of the emergency"
    )


    latitude: float = Field(
        ge=-90,
        le=90,
        description="Approximate latitude of the area"
    )

    longitude: float = Field(
        ge=-180,
        le=180,
        description="Approximate longitude of the area"
    )


    household_size: int = Field(
        ge=1,
        le=30,
        description="Total number of people in the household"
    )

    elderly_count: int = Field(
        ge=0,
        le=30,
        description="Number of elderly people"
    )

    children_under_5: int = Field(
        ge=0,
        le=30,
        description="Number of children under five"
    )

    shelter_condition: Literal[
        "none",
        "poor",
        "temporary",
        "adequate"
    ]

    winter_protection: Literal[
        "none",
        "limited",
        "sufficient"
    ]

    description: str = Field(
        min_length=10,
        max_length=1000,
        description="Natural language description of the emergency"
    )
