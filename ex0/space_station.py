from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    try:
        valid_data = {
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 6,
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2026-06-15T10:00:00Z",
            "is_operational": True
        }
        valid_station = SpaceStation(**valid_data)
        print(f"ID: {valid_station.station_id}")
        print(f"Name: {valid_station.name}")
        print(f"Crew: {valid_station.crew_size} people")
        print(f"Power: {valid_station.power_level:.1f}%")
        print(f"Oxygen: {valid_station.oxygen_level:.1f}%")
        print(f"Status: {'Operational' if valid_station.
                         is_operational else 'Maintenance'}")
        if valid_station.notes:
            print(f"Notes: {valid_station.notes}")
        # print(f"Last Maintenance: {valid_station.last_
        # maintenance.strftime('%Y-%m-%d %H:%M:%S')}")
        print()
    except ValidationError as e:
        print(f"Error creating valid station (this should not happen): {e}")
    print("========================================")
    print("Expected validation error:")
    invalid_station_data = {
        "station_id": "TOOLONG123456",
        "name": "Test Station",
        "crew_size": 25,
        "power_level": 85.0,
        "oxygen_level": 92.0,
        "last_maintenance": "2024-01-15T10:30:00",
        "is_operational": True
        }
    try:
        SpaceStation(**invalid_station_data)
        print("Invalid station created successfully (this should not happen).")
    except ValidationError as e:
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
