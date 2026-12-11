from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Publication")


@_attrs_define
class Publication:
    """
    Attributes:
        id (str):
        file_id (str):
        version_id (str):
        state (str):
        scan (None | str):
        ipfs_url (None | str):
        https_url (None | str):
        created_at (datetime.datetime):
        ended_at (datetime.datetime | None):
        ended_reason (None | str):
    """

    id: str
    file_id: str
    version_id: str
    state: str
    scan: None | str
    ipfs_url: None | str
    https_url: None | str
    created_at: datetime.datetime
    ended_at: datetime.datetime | None
    ended_reason: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        file_id = self.file_id

        version_id = self.version_id

        state = self.state

        scan: None | str
        scan = self.scan

        ipfs_url: None | str
        ipfs_url = self.ipfs_url

        https_url: None | str
        https_url = self.https_url

        created_at = self.created_at.isoformat()

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        ended_reason: None | str
        ended_reason = self.ended_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "file_id": file_id,
                "version_id": version_id,
                "state": state,
                "scan": scan,
                "ipfs_url": ipfs_url,
                "https_url": https_url,
                "created_at": created_at,
                "ended_at": ended_at,
                "ended_reason": ended_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        file_id = d.pop("file_id")

        version_id = d.pop("version_id")

        state = d.pop("state")

        def _parse_scan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scan = _parse_scan(d.pop("scan"))

        def _parse_ipfs_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ipfs_url = _parse_ipfs_url(d.pop("ipfs_url"))

        def _parse_https_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        https_url = _parse_https_url(d.pop("https_url"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("ended_at"))

        def _parse_ended_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ended_reason = _parse_ended_reason(d.pop("ended_reason"))

        publication = cls(
            id=id,
            file_id=file_id,
            version_id=version_id,
            state=state,
            scan=scan,
            ipfs_url=ipfs_url,
            https_url=https_url,
            created_at=created_at,
            ended_at=ended_at,
            ended_reason=ended_reason,
        )

        return publication
