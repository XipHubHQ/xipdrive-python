from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="KeywordsDataItemType1")


@_attrs_define
class KeywordsDataItemType1:
    """
    Attributes:
        id (str):
        name (str):
        kind (Literal['number']):
    """

    id: str
    name: str
    kind: Literal["number"]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        kind = cast(Literal["number"], d.pop("kind"))
        if kind != "number":
            raise ValueError(f"kind must match const 'number', got '{kind}'")

        keywords_data_item_type_1 = cls(
            id=id,
            name=name,
            kind=kind,
        )

        return keywords_data_item_type_1
