from typing import Literal

ListPinsMatch = Literal["exact", "iexact", "ipartial", "partial"]

LIST_PINS_MATCH_VALUES: set[ListPinsMatch] = {
    "exact",
    "iexact",
    "ipartial",
    "partial",
}


def check_list_pins_match(value: str) -> ListPinsMatch:
    if value in LIST_PINS_MATCH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PINS_MATCH_VALUES!r}")
