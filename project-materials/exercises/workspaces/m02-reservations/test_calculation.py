from mixed_reservations import Reservation, total_minutes_for_room
import pytest

# Test 1
# A list containing at least two reservations for the requested room and at least one for another room. Only the requested room contributes to the total.

def test_sum_only_requested_room() -> None:
        reservations: list[Reservation] = [
            {"reservation_id": 101, "room": "A", "duration": 45, "duration_unit": "minutes"},
            {"reservation_id": 102, "room": "B", "duration": 10, "duration_unit": "minutes"},
            {"reservation_id": 103, "room": "A", "duration": 55, "duration_unit": "minutes"},
            {"reservation_id": 104, "room": "B", "duration": 20, "duration_unit": "minutes"}
        ]
        result = total_minutes_for_room(reservations, "B")
        assert result == 30

# Test 2
# A nonempty list with no reservations for the requested room. Expect 0.

def test_sum_no_reservations() -> None:
        reservations: list[Reservation] = [
            {"reservation_id": 101, "room": "A", "duration": 45, "duration_unit": "minutes"},
            {"reservation_id": 103, "room": "A", "duration": 55, "duration_unit": "minutes"},
        ]
        result = total_minutes_for_room(reservations, "B")
        assert result == 0

# Test 3
# An empty list. Expect 0.

def test_sum_empty_list() -> None:
        reservations: list[Reservation] = [
        ]
        result = total_minutes_for_room(reservations, "B")
        assert result == 0