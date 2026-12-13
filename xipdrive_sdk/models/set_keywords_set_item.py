from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.set_keywords_set_item_value_type_2 import SetKeywordsSetItemValueType2


T = TypeVar("T", bound="SetKeywordsSetItem")


@_attrs_define
class SetKeywordsSetItem:
    """
    Attributes:
        keyword_id (str):
        value (float | SetKeywordsSetItemValueType2 | str):
    """

    keyword_id: str
    value: float | SetKeywordsSetItemValueType2 | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.set_keywords_set_item_value_type_2 import SetKeywordsSetItemValueType2  # noqa: PLC0415

        keyword_id = self.keyword_id

        value: dict[str, Any] | float | str
        if isinstance(self.value, SetKeywordsSetItemValueType2):
            value = self.value.to_dict()
        else:
            value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keyword_id": keyword_id,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_keywords_set_item_value_type_2 import SetKeywordsSetItemValueType2  # noqa: PLC0415

        d = dict(src_dict)
        keyword_id = d.pop("keyword_id")

        def _parse_value(data: object) -> float | SetKeywordsSetItemValueType2 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = SetKeywordsSetItemValueType2.from_dict(data)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(float | SetKeywordsSetItemValueType2 | str, data)

        value = _parse_value(d.pop("value"))

        set_keywords_set_item = cls(
            keyword_id=keyword_id,
            value=value,
        )

        return set_keywords_set_item
