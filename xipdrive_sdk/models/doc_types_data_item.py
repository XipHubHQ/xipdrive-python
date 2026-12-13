from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.doc_types_data_item_keywords_item import DocTypesDataItemKeywordsItem


T = TypeVar("T", bound="DocTypesDataItem")


@_attrs_define
class DocTypesDataItem:
    """
    Attributes:
        id (str):
        name (str):
        keywords (list[DocTypesDataItemKeywordsItem]):
    """

    id: str
    name: str
    keywords: list[DocTypesDataItemKeywordsItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        keywords = []
        for keywords_item_data in self.keywords:
            keywords_item = keywords_item_data.to_dict()
            keywords.append(keywords_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "keywords": keywords,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.doc_types_data_item_keywords_item import DocTypesDataItemKeywordsItem  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        keywords = []
        _keywords = d.pop("keywords")
        for keywords_item_data in _keywords:
            keywords_item = DocTypesDataItemKeywordsItem.from_dict(keywords_item_data)

            keywords.append(keywords_item)

        doc_types_data_item = cls(
            id=id,
            name=name,
            keywords=keywords,
        )

        return doc_types_data_item
