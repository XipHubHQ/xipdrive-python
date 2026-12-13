from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImportZip")


@_attrs_define
class ImportZip:
    """
    Attributes:
        file_id (str):
        index (str): The path in the zip of the CSV file that names each file's type and values.
    """

    file_id: str
    index: str

    def to_dict(self) -> dict[str, Any]:
        file_id = self.file_id

        index = self.index

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "file_id": file_id,
                "index": index,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_id = d.pop("file_id")

        index = d.pop("index")

        import_zip = cls(
            file_id=file_id,
            index=index,
        )

        return import_zip
