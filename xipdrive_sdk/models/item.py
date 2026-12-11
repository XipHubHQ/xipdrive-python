from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Item")


@_attrs_define
class Item:
    """
    Attributes:
        id (str):
        type_ (str):
        space_id (str):
        parent_id (None | str):
        name (str):
        created_at (datetime.datetime):
        size_bytes (int | None):
        media_type (None | str):
        scan (None | str):
    """

    id: str
    type_: str
    space_id: str
    parent_id: None | str
    name: str
    created_at: datetime.datetime
    size_bytes: int | None
    media_type: None | str
    scan: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        space_id = self.space_id

        parent_id: None | str
        parent_id = self.parent_id

        name = self.name

        created_at = self.created_at.isoformat()

        size_bytes: int | None
        size_bytes = self.size_bytes

        media_type: None | str
        media_type = self.media_type

        scan: None | str
        scan = self.scan

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "space_id": space_id,
                "parent_id": parent_id,
                "name": name,
                "created_at": created_at,
                "size_bytes": size_bytes,
                "media_type": media_type,
                "scan": scan,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        space_id = d.pop("space_id")

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        name = d.pop("name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_size_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        size_bytes = _parse_size_bytes(d.pop("size_bytes"))

        def _parse_media_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        media_type = _parse_media_type(d.pop("media_type"))

        def _parse_scan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scan = _parse_scan(d.pop("scan"))

        item = cls(
            id=id,
            type_=type_,
            space_id=space_id,
            parent_id=parent_id,
            name=name,
            created_at=created_at,
            size_bytes=size_bytes,
            media_type=media_type,
            scan=scan,
        )

        return item
