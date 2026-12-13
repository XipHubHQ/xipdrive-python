from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.complete_file_upload_values_item_value_type_2 import (
        CompleteFileUploadValuesItemValueType2,
    )


T = TypeVar("T", bound="CompleteFileUploadValuesItem")


@_attrs_define
class CompleteFileUploadValuesItem:
    """
    Attributes:
        keyword_id (str):
        value (CompleteFileUploadValuesItemValueType2 | float | str):
    """

    keyword_id: str
    value: CompleteFileUploadValuesItemValueType2 | float | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.complete_file_upload_values_item_value_type_2 import (
            CompleteFileUploadValuesItemValueType2,  # noqa: PLC0415
        )

        keyword_id = self.keyword_id

        value: dict[str, Any] | float | str
        if isinstance(self.value, CompleteFileUploadValuesItemValueType2):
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
        from ..models.complete_file_upload_values_item_value_type_2 import (
            CompleteFileUploadValuesItemValueType2,  # noqa: PLC0415
        )

        d = dict(src_dict)
        keyword_id = d.pop("keyword_id")

        def _parse_value(data: object) -> CompleteFileUploadValuesItemValueType2 | float | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = CompleteFileUploadValuesItemValueType2.from_dict(data)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CompleteFileUploadValuesItemValueType2 | float | str, data)

        value = _parse_value(d.pop("value"))

        complete_file_upload_values_item = cls(
            keyword_id=keyword_id,
            value=value,
        )

        return complete_file_upload_values_item
