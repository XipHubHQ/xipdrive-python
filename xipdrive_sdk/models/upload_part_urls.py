from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.upload_part_urls_parts_item import UploadPartUrlsPartsItem


T = TypeVar("T", bound="UploadPartUrls")


@_attrs_define
class UploadPartUrls:
    """
    Attributes:
        parts (list[UploadPartUrlsPartsItem]):
    """

    parts: list[UploadPartUrlsPartsItem]

    def to_dict(self) -> dict[str, Any]:
        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "parts": parts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.upload_part_urls_parts_item import UploadPartUrlsPartsItem  # noqa: PLC0415

        d = dict(src_dict)
        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = UploadPartUrlsPartsItem.from_dict(parts_item_data)

            parts.append(parts_item)

        upload_part_urls = cls(
            parts=parts,
        )

        return upload_part_urls
