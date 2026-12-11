from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.space_changed_event_data import SpaceChangedEventData


T = TypeVar("T", bound="SpaceChangedEvent")


@_attrs_define
class SpaceChangedEvent:
    """
    Attributes:
        id (str):
        type_ (Literal['space.changed']):
        api_version (str):
        created_at (datetime.datetime):
        data (SpaceChangedEventData):
    """

    id: str
    type_: Literal["space.changed"]
    api_version: str
    created_at: datetime.datetime
    data: SpaceChangedEventData

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        api_version = self.api_version

        created_at = self.created_at.isoformat()

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "api_version": api_version,
                "created_at": created_at,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_changed_event_data import SpaceChangedEventData  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = cast(Literal["space.changed"], d.pop("type"))
        if type_ != "space.changed":
            raise ValueError(f"type must match const 'space.changed', got '{type_}'")

        api_version = d.pop("api_version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        data = SpaceChangedEventData.from_dict(d.pop("data"))

        space_changed_event = cls(
            id=id,
            type_=type_,
            api_version=api_version,
            created_at=created_at,
            data=data,
        )

        return space_changed_event
