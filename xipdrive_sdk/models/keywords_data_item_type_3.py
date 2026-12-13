from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="KeywordsDataItemType3")


@_attrs_define
class KeywordsDataItemType3:
    """
    Attributes:
        id (str):
        name (str):
        kind (Literal['money']):
        currency (str):
    """

    id: str
    name: str
    kind: Literal["money"]
    currency: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        kind = self.kind

        currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "kind": kind,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        kind = cast(Literal["money"], d.pop("kind"))
        if kind != "money":
            raise ValueError(f"kind must match const 'money', got '{kind}'")

        currency = d.pop("currency")

        keywords_data_item_type_3 = cls(
            id=id,
            name=name,
            kind=kind,
            currency=currency,
        )

        return keywords_data_item_type_3
