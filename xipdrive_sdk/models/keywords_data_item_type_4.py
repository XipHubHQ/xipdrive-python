from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.keywords_data_item_type_4_options_item import KeywordsDataItemType4OptionsItem


T = TypeVar("T", bound="KeywordsDataItemType4")


@_attrs_define
class KeywordsDataItemType4:
    """
    Attributes:
        id (str):
        name (str):
        kind (Literal['list']):
        options (list[KeywordsDataItemType4OptionsItem]):
    """

    id: str
    name: str
    kind: Literal["list"]
    options: list[KeywordsDataItemType4OptionsItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        kind = self.kind

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "kind": kind,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.keywords_data_item_type_4_options_item import KeywordsDataItemType4OptionsItem  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        kind = cast(Literal["list"], d.pop("kind"))
        if kind != "list":
            raise ValueError(f"kind must match const 'list', got '{kind}'")

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = KeywordsDataItemType4OptionsItem.from_dict(options_item_data)

            options.append(options_item)

        keywords_data_item_type_4 = cls(
            id=id,
            name=name,
            kind=kind,
            options=options,
        )

        return keywords_data_item_type_4
