from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompleteFileUploadValuesItemValueType2")


@_attrs_define
class CompleteFileUploadValuesItemValueType2:
    """
    Attributes:
        amount_minor (int): The amount, an integer in its currency's minor unit.
        currency (str): The money keyword's currency, an ISO 4217 code.
    """

    amount_minor: int
    currency: str

    def to_dict(self) -> dict[str, Any]:
        amount_minor = self.amount_minor

        currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount_minor": amount_minor,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount_minor = d.pop("amount_minor")

        currency = d.pop("currency")

        complete_file_upload_values_item_value_type_2 = cls(
            amount_minor=amount_minor,
            currency=currency,
        )

        return complete_file_upload_values_item_value_type_2
