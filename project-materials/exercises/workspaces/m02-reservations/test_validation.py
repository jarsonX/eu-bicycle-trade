from mixed_reservations import Reservation, validate_reservations
import pytest

# Test 1

def test_id_uniqueness() -> None:
    reservations: list[Reservation] = [
        {"reservation_id": 101, "room": "A", "duration": 25, "duration_unit": "minutes"},
        {"reservation_id": 101, "room": "B", "duration": 30, "duration_unit": "minutes"},
        {"reservation_id": 103, "room": "A", "duration": 50, "duration_unit": "minutes"},
        {"reservation_id": 104, "room": "B", "duration": 45, "duration_unit": "minutes"}
    ]
    with pytest.raises(ValueError):
        validate_reservations(reservations)

# Test 2

def test_duration_in_minutes() -> None:
    reservations: list[Reservation] = [
        {"reservation_id": 101, "room": "A", "duration": 25, "duration_unit": "minutes"},
        {"reservation_id": 102, "room": "B", "duration": 2, "duration_unit": "hours"},
        {"reservation_id": 103, "room": "A", "duration": 50, "duration_unit": "minutes"},
        {"reservation_id": 104, "room": "B", "duration": 45, "duration_unit": "minutes"}
    ]  
    with pytest.raises(ValueError):
        validate_reservations(reservations)

# Test 3

def test_duration_negative() -> None:
    reservations: list[Reservation] = [
        {"reservation_id": 101, "room": "A", "duration": 25, "duration_unit": "minutes"},
        {"reservation_id": 102, "room": "B", "duration": 30, "duration_unit": "minutes"},
        {"reservation_id": 103, "room": "A", "duration": -50, "duration_unit": "minutes"},
        {"reservation_id": 104, "room": "B", "duration": 45, "duration_unit": "minutes"}
    ] 
    with pytest.raises(ValueError):
        validate_reservations(reservations)

# Test 4

def test_duration_zero() -> None:
    reservations: list[Reservation] = [
        {"reservation_id": 101, "room": "A", "duration": 25, "duration_unit": "minutes"},
        {"reservation_id": 102, "room": "B", "duration": 30, "duration_unit": "minutes"},
        {"reservation_id": 103, "room": "A", "duration": 50, "duration_unit": "minutes"},
        {"reservation_id": 104, "room": "B", "duration": 0, "duration_unit": "minutes"}
    ]
    with pytest.raises(ValueError):
        validate_reservations(reservations)