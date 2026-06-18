from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate_mission_rules(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        capcom = False
        for crewmemb in self.crew:
            if crewmemb.rank in (Rank.captain, Rank.commander):
                capcom = True
                break
        if not capcom:
            raise ValueError("Mission must have at least"
                             " one Commander or Captain")
        exp = 0
        for crewmemb in self.crew:
            if crewmemb.years_experience >= 5:
                exp = exp + 1
        if self.duration_days > 365 and exp < len(self.crew)/2:
            raise ValueError("Long missions (>365) requires"
                             " '50%' experienced crew (5+ years)")
        for crewmemb in self.crew:
            if not crewmemb.is_active:
                raise ValueError("All crew members must be active")
        return self


def demonstration() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    try:
        valid_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime(2024, 6, 15, 3, 5, 12),
            duration_days=900,
            crew=[
                CrewMember(
                    member_id="CM001",
                    name="Sarah Connor",
                    rank=Rank.commander,
                    age=43,
                    specialization="Mission Command",
                    years_experience=19,
                    is_active=True
                ),
                CrewMember(
                    member_id="CM002",
                    name="John Smith",
                    rank=Rank.lieutenant,
                    age=43,
                    specialization="Navigation",
                    years_experience=30,
                    is_active=True
                ),
                CrewMember(
                    member_id="CM003",
                    name="Alice Johnson",
                    rank=Rank.officer,
                    age=35,
                    specialization="Engineering",
                    years_experience=15,
                    is_active=True
                )
            ],
            mission_status="planned",
            budget_millions=2500.0
        )
        print(f"Mission: {valid_mission.mission_name}")
        print(f"ID: {valid_mission.mission_id}")
        print(f"Destination: {valid_mission.destination}")
        print(f"Duration: {valid_mission.duration_days} days")
        print(f"Budget: ${valid_mission.budget_millions}M")
        print(f"Crew size: {len(valid_mission.crew)}")
        print("Crew members:")
        for member in valid_mission.crew:
            print(f"- {member.name} ({member.rank.value})"
                  f" - {member.specialization}")
        print("\n=========================================")
    except ValidationError as e:
        print(f"Validation Error: {e}")

    print("Expected validation error:")
    try:
        SpaceMission(
            mission_id='M2024_EUROPA',
            mission_name='Europa Colony Mission',
            destination='Europa',
            launch_date=datetime(2024, 2, 7),
            duration_days=666,
            crew=[
                CrewMember(
                    member_id="CM022",
                    name="John Garcia",
                    rank=Rank.cadet,
                    age=46,
                    specialization="Security",
                    years_experience=25,
                    is_active=True
                ),
                CrewMember(
                    member_id="CM023",
                    name="Michael Johnson",
                    rank=Rank.officer,
                    age=54,
                    specialization="Research",
                    years_experience=30,
                    is_active=True
                ),
            ],
            mission_status='planned',
            budget_millions=4976.0
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'].removeprefix("Value error, "))


if __name__ == "__main__":
    demonstration()
