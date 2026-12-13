from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DocTypesDataItemKeywordsItem")


@_attrs_define
class DocTypesDataItemKeywordsItem:
    """
    Attributes:
        keyword_id (str):
        required (bool):
    """

    keyword_id: str
    required: bool

    def to_dict(self) -> dict[str, Any]:
        keyword_id = self.keyword_id

        required = self.required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keyword_id": keyword_id,
                "required": required,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        keyword_id = d.pop("keyword_id")

        required = d.pop("required")

        doc_types_data_item_keywords_item = cls(
            keyword_id=keyword_id,
            required=required,
        )

        return doc_types_data_item_keywords_item
