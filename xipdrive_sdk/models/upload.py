from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.upload_parts_item import UploadPartsItem


T = TypeVar("T", bound="Upload")


@_attrs_define
class Upload:
    """
    Attributes:
        id (str):
        size_bytes (int):
        part_size_bytes (int):
        part_count (int):
        expires_at (datetime.datetime):
        parts (list[UploadPartsItem]):
    """

    id: str
    size_bytes: int
    part_size_bytes: int
    part_count: int
    expires_at: datetime.datetime
    parts: list[UploadPartsItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        size_bytes = self.size_bytes

        part_size_bytes = self.part_size_bytes

        part_count = self.part_count

        expires_at = self.expires_at.isoformat()

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "size_bytes": size_bytes,
                "part_size_bytes": part_size_bytes,
                "part_count": part_count,
                "expires_at": expires_at,
                "parts": parts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.upload_parts_item import UploadPartsItem  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        size_bytes = d.pop("size_bytes")

        part_size_bytes = d.pop("part_size_bytes")

        part_count = d.pop("part_count")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = UploadPartsItem.from_dict(parts_item_data)

            parts.append(parts_item)

        upload = cls(
            id=id,
            size_bytes=size_bytes,
            part_size_bytes=part_size_bytes,
            part_count=part_count,
            expires_at=expires_at,
            parts=parts,
        )

        return upload
