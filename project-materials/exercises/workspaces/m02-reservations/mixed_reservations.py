# ----------------------------------------------------------------
# Setup
# ----------------------------------------------------------------

import json
from pathlib import Path
from typing import TypedDict


# ----------------------------------------------------------------
# Variables
# ----------------------------------------------------------------

input_path = Path(__file__).with_name("reservations.json")
requested_room = "B"


# ----------------------------------------------------------------
# Classes
# ----------------------------------------------------------------

class Reservation(TypedDict):
    reservation_id: int
    room: str
    duration: int
    duration_unit: str


# ----------------------------------------------------------------
# Functions
# ----------------------------------------------------------------

def load_reservations(
        input_path: Path,
        encoding: str    
) -> list[Reservation]:
    '''Return dataset'''

    return json.loads(input_path.read_text(encoding=encoding))


def filter_reservations(
        reservations: list[Reservation],
        requested_room: str
) -> list[Reservation]:

    return [
        reservation
        for reservation in reservations
        if reservation["room"] == requested_room
    ]


def validate_reservations(
        reservations: list[Reservation],
) -> None:
    '''Validate dataset'''
    
    ids = [reservation["reservation_id"] for reservation in reservations]

    seen_ids = set()
    for reservation_id in ids:
        if reservation_id in seen_ids:
            raise ValueError(f"Reservation {reservation_id} is not unique.")
        seen_ids.add(reservation_id)
    
    for reservation in reservations:

        if reservation["duration_unit"] != "minutes":
            raise ValueError(f"Duration unit should be equal to minutes. Please check reservation_id {reservation['reservation_id']}.")

        if reservation["duration"] <= 0:
            raise ValueError(f"Duration should be higher than 0. Please check reservation_id {reservation['reservation_id']}.")
        
        if not reservation["room"].strip():
            raise ValueError(f"Room label needs to clearly identify a room. Please check reservation_id {reservation['reservation_id']}.")


def total_minutes_for_room(
        reservations: list[Reservation],
        requested_room: str
) -> int:

    return sum(
        reservation["duration"]
        for reservation in reservations
        if reservation["room"] == requested_room
    )
    
# ----------------------------------------------------------------
# Output
# ----------------------------------------------------------------

if __name__ == "__main__":

    reservation_data = load_reservations(
        input_path=input_path,
        encoding="utf-8"
    )

    try:
        validate_reservations(reservation_data)
        print(reservation_data)
    except ValueError as exc:
        print(exc)

