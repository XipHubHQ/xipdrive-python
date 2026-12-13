from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.complete_file_upload_parts_item import CompleteFileUploadPartsItem
    from ..models.complete_file_upload_values_item import CompleteFileUploadValuesItem


T = TypeVar("T", bound="CompleteFileUpload")


@_attrs_define
class CompleteFileUpload:
    """
    Attributes:
        name (str): The file's name in the key's folder or space: a character no name may hold is replaced, and a name
            taken there is numbered apart.
        parts (list[CompleteFileUploadPartsItem]):
        doc_type_id (None | str | Unset): The team's document type the file is made of, or null for none; the type its
            folder gives new files where it names none.
        values (list[CompleteFileUploadValuesItem] | Unset): Values to set on the file as it is made.
        clear (list[str] | Unset): The keywords that take no value, not even the folder's default's.
    """

    name: str
    parts: list[CompleteFileUploadPartsItem]
    doc_type_id: None | str | Unset = UNSET
    values: list[CompleteFileUploadValuesItem] | Unset = UNSET
    clear: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        doc_type_id: None | str | Unset
        if isinstance(self.doc_type_id, Unset):
            doc_type_id = UNSET
        else:
            doc_type_id = self.doc_type_id

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        clear: list[str] | Unset = UNSET
        if not isinstance(self.clear, Unset):
            clear = self.clear

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "parts": parts,
            }
        )
        if doc_type_id is not UNSET:
            field_dict["doc_type_id"] = doc_type_id
        if values is not UNSET:
            field_dict["values"] = values
        if clear is not UNSET:
            field_dict["clear"] = clear

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.complete_file_upload_parts_item import CompleteFileUploadPartsItem  # noqa: PLC0415
        from ..models.complete_file_upload_values_item import CompleteFileUploadValuesItem  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = CompleteFileUploadPartsItem.from_dict(parts_item_data)

            parts.append(parts_item)

        def _parse_doc_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        doc_type_id = _parse_doc_type_id(d.pop("doc_type_id", UNSET))

        _values = d.pop("values", UNSET)
        values: list[CompleteFileUploadValuesItem] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = CompleteFileUploadValuesItem.from_dict(values_item_data)

                values.append(values_item)

        clear = cast(list[str], d.pop("clear", UNSET))

        complete_file_upload = cls(
            name=name,
            parts=parts,
            doc_type_id=doc_type_id,
            values=values,
            clear=clear,
        )

        return complete_file_upload
