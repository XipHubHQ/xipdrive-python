from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUpload")


@_attrs_define
class CreateUpload:
    """
    Attributes:
        size_bytes (int): The file's size in bytes.
        media_type (str | Unset): Its media type, such as `image/png`; `application/octet-stream` without it.
    """

    size_bytes: int
    media_type: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        size_bytes = self.size_bytes

        media_type = self.media_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "size_bytes": size_bytes,
            }
        )
        if media_type is not UNSET:
            field_dict["media_type"] = media_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        size_bytes = d.pop("size_bytes")

        media_type = d.pop("media_type", UNSET)

        create_upload = cls(
            size_bytes=size_bytes,
            media_type=media_type,
        )

        return create_upload
