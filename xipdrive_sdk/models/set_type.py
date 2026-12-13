from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.set_type_values_item import SetTypeValuesItem


T = TypeVar("T", bound="SetType")


@_attrs_define
class SetType:
    """
    Attributes:
        doc_type_id (None | str): The team's document type, or null for none.
        values (list[SetTypeValuesItem] | Unset): Values to set in the same change.
        confirm_ends_now (bool | Unset): `true` to go on where the new type's rule has ended the file's time: the file
            moves to the team's trash, unless a hold covers it, when it keeps its new type and its end acts after the hold's
            release. It needs `delete` beside `edit`.
    """

    doc_type_id: None | str
    values: list[SetTypeValuesItem] | Unset = UNSET
    confirm_ends_now: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        doc_type_id: None | str
        doc_type_id = self.doc_type_id

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        confirm_ends_now = self.confirm_ends_now

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "doc_type_id": doc_type_id,
            }
        )
        if values is not UNSET:
            field_dict["values"] = values
        if confirm_ends_now is not UNSET:
            field_dict["confirm_ends_now"] = confirm_ends_now

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_type_values_item import SetTypeValuesItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_doc_type_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        doc_type_id = _parse_doc_type_id(d.pop("doc_type_id"))

        _values = d.pop("values", UNSET)
        values: list[SetTypeValuesItem] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = SetTypeValuesItem.from_dict(values_item_data)

                values.append(values_item)

        confirm_ends_now = d.pop("confirm_ends_now", UNSET)

        set_type = cls(
            doc_type_id=doc_type_id,
            values=values,
            confirm_ends_now=confirm_ends_now,
        )

        return set_type
