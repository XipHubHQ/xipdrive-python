from typing import Literal

ListEventsType = Literal["space.changed", "webhook.test"]

LIST_EVENTS_TYPE_VALUES: set[ListEventsType] = {
    "space.changed",
    "webhook.test",
}


def check_list_events_type(value: str) -> ListEventsType:
    if value in LIST_EVENTS_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_EVENTS_TYPE_VALUES!r}")
