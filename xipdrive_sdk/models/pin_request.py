from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pin import Pin
    from ..models.pin_request_info import PinRequestInfo


T = TypeVar("T", bound="PinRequest")


@_attrs_define
class PinRequest:
    """
    Attributes:
        requestid (str):
        status (str):
        created (datetime.datetime):
        pin (Pin):
        delegates (list[str]): Addresses to connect to, so that the content is found sooner.
        info (PinRequestInfo | Unset):
    """

    requestid: str
    status: str
    created: datetime.datetime
    pin: Pin
    delegates: list[str]
    info: PinRequestInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        requestid = self.requestid

        status = self.status

        created = self.created.isoformat()

        pin = self.pin.to_dict()

        delegates = self.delegates

        info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requestid": requestid,
                "status": status,
                "created": created,
                "pin": pin,
                "delegates": delegates,
            }
        )
        if info is not UNSET:
            field_dict["info"] = info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pin import Pin  # noqa: PLC0415
        from ..models.pin_request_info import PinRequestInfo  # noqa: PLC0415

        d = dict(src_dict)
        requestid = d.pop("requestid")

        status = d.pop("status")

        created = datetime.datetime.fromisoformat(d.pop("created"))

        pin = Pin.from_dict(d.pop("pin"))

        delegates = cast(list[str], d.pop("delegates"))

        _info = d.pop("info", UNSET)
        info: PinRequestInfo | Unset
        if isinstance(_info, Unset):
            info = UNSET
        else:
            info = PinRequestInfo.from_dict(_info)

        pin_request = cls(
            requestid=requestid,
            status=status,
            created=created,
            pin=pin,
            delegates=delegates,
            info=info,
        )

        return pin_request
