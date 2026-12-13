from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuditPublicKey")


@_attrs_define
class AuditPublicKey:
    """
    Attributes:
        key_id (str):
        spki_pem (str):
    """

    key_id: str
    spki_pem: str

    def to_dict(self) -> dict[str, Any]:
        key_id = self.key_id

        spki_pem = self.spki_pem

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key_id": key_id,
                "spki_pem": spki_pem,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_id = d.pop("key_id")

        spki_pem = d.pop("spki_pem")

        audit_public_key = cls(
            key_id=key_id,
            spki_pem=spki_pem,
        )

        return audit_public_key
