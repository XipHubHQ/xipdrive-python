from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pin_meta import PinMeta


T = TypeVar("T", bound="Pin")


@_attrs_define
class Pin:
    """
    Attributes:
        cid (str): The content ID to pin: one file, recursively.
        name (str | Unset):
        origins (list[str] | Unset): Addresses of nodes that hold the content, which are asked first.
        meta (PinMeta | Unset):
    """

    cid: str
    name: str | Unset = UNSET
    origins: list[str] | Unset = UNSET
    meta: PinMeta | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        name = self.name

        origins: list[str] | Unset = UNSET
        if not isinstance(self.origins, Unset):
            origins = self.origins

        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cid": cid,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if origins is not UNSET:
            field_dict["origins"] = origins
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pin_meta import PinMeta  # noqa: PLC0415

        d = dict(src_dict)
        cid = d.pop("cid")

        name = d.pop("name", UNSET)

        origins = cast(list[str], d.pop("origins", UNSET))

        _meta = d.pop("meta", UNSET)
        meta: PinMeta | Unset
        if isinstance(_meta, Unset):
            meta = UNSET
        else:
            meta = PinMeta.from_dict(_meta)

        pin = cls(
            cid=cid,
            name=name,
            origins=origins,
            meta=meta,
        )

        return pin
