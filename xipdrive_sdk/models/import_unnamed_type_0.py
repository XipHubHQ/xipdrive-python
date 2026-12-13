from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImportUnnamedType0")


@_attrs_define
class ImportUnnamedType0:
    """
    Attributes:
        count (int):
        first (list[str]):
    """

    count: int
    first: list[str]

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        first = self.first

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "first": first,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        first = cast(list[str], d.pop("first"))

        import_unnamed_type_0 = cls(
            count=count,
            first=first,
        )

        return import_unnamed_type_0
