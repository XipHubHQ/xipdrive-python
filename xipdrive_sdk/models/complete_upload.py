from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.complete_upload_parts_item import CompleteUploadPartsItem


T = TypeVar("T", bound="CompleteUpload")


@_attrs_define
class CompleteUpload:
    """
    Attributes:
        name (str): The file's name in the key's folder or space: a character no name may hold is replaced, and a name
            taken there is numbered apart.
        parts (list[CompleteUploadPartsItem]):
    """

    name: str
    parts: list[CompleteUploadPartsItem]

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "parts": parts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.complete_upload_parts_item import CompleteUploadPartsItem  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = CompleteUploadPartsItem.from_dict(parts_item_data)

            parts.append(parts_item)

        complete_upload = cls(
            name=name,
            parts=parts,
        )

        return complete_upload
