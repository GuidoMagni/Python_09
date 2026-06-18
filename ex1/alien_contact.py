# @model_validator(mode=’after’)

from datetime import datetime
from typing import Optional
from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def validate_alien_contact_rules(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type == ContactType.telepathic and (
                                    self.witness_count < 3):
            raise ValueError("Telepathic contact requires"
                             " at least 3 witnesses")
        if self.signal_strength > 7.0 and (self.message_received is None or
                                           not self.message_received.strip()):
            raise ValueError("Strong signals (> 7.0) should"
                             " include a received message")
        return self


def demonstration() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    try:
        valid_report = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2024, 5, 10, 14, 30),
            location="Area 51, Nevada",
            contact_type=ContactType.radio,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received='Greetings from Zeta Reticuli',
            is_verified=True
        )
        print(f"ID: {valid_report.contact_id}")
        print(f"Type: {valid_report.contact_type.value}")
        print(f"Location: {valid_report.location}")
        print(f"Signal: {valid_report.signal_strength}/10")
        print(f"Duration: {valid_report.duration_minutes} minutes")
        print(f"Witnesses: {valid_report.witness_count}")
        print(f"Message: '{valid_report.message_received}'")
        print("\n======================================")
    except ValidationError as e:
        print(f"Validation Error: {e}")

    print("Expected validation error:")
    try:
        AlienContact(
            contact_id="AC_2026_003",
            timestamp=datetime(2026, 3, 20, 22, 0),
            location="Jupiter's Europa",
            contact_type=ContactType.telepathic,
            signal_strength=6.0,
            duration_minutes=10,
            witness_count=2,  # This violates the rule (needs >= 3)
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'].removeprefix("Value error, "))


if __name__ == "__main__":
    demonstration()
