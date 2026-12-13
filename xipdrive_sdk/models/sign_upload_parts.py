from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SignUploadParts")


@_attrs_define
class SignUploadParts:
    """
    Attributes:
        part_numbers (list[int]):
    """

    part_numbers: list[int]

    def to_dict(self) -> dict[str, Any]:
        part_numbers = self.part_numbers

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "part_numbers": part_numbers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        part_numbers = cast(list[int], d.pop("part_numbers"))

        sign_upload_parts = cls(
            part_numbers=part_numbers,
        )

        return sign_upload_parts
