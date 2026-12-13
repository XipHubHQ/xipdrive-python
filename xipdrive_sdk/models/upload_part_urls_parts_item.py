from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UploadPartUrlsPartsItem")


@_attrs_define
class UploadPartUrlsPartsItem:
    """
    Attributes:
        part_number (int):
        url (str):
        expires_at (datetime.datetime):
    """

    part_number: int
    url: str
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        part_number = self.part_number

        url = self.url

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "part_number": part_number,
                "url": url,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        part_number = d.pop("part_number")

        url = d.pop("url")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        upload_part_urls_parts_item = cls(
            part_number=part_number,
            url=url,
            expires_at=expires_at,
        )

        return upload_part_urls_parts_item
