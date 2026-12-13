from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_pins_match import ListPinsMatch
from ...models.pin_error import PinError
from ...models.pin_results import PinResults
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    cid: str | Unset = UNSET,
    name: str | Unset = UNSET,
    match: ListPinsMatch | Unset = "exact",
    status: str | Unset = "pinned",
    before: str | Unset = UNSET,
    after: str | Unset = UNSET,
    limit: int | Unset = 10,
    meta: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cid"] = cid

    params["name"] = name

    json_match: str | Unset = UNSET
    if not isinstance(match, Unset):
        json_match = match

    params["match"] = json_match

    params["status"] = status

    params["before"] = before

    params["after"] = after

    params["limit"] = limit

    params["meta"] = meta

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/pins",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PinError | PinResults | None:
    if response.status_code == 200:
        response_200 = PinResults.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PinError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PinError.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = PinError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = PinError.from_dict(response.json())

        return response_409

    if 400 <= response.status_code <= 499:
        response_4xx = PinError.from_dict(response.json())

        return response_4xx

    if 500 <= response.status_code <= 599:
        response_5xx = PinError.from_dict(response.json())

        return response_5xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PinError | PinResults]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cid: str | Unset = UNSET,
    name: str | Unset = UNSET,
    match: ListPinsMatch | Unset = "exact",
    status: str | Unset = "pinned",
    before: str | Unset = UNSET,
    after: str | Unset = UNSET,
    limit: int | Unset = 10,
    meta: str | Unset = UNSET,
) -> Response[PinError | PinResults]:
    """List the key’s pin requests

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        cid (str | Unset):
        name (str | Unset):
        match (ListPinsMatch | Unset):  Default: 'exact'.
        status (str | Unset):  Default: 'pinned'.
        before (str | Unset):
        after (str | Unset):
        limit (int | Unset):  Default: 10.
        meta (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PinError | PinResults]
    """

    kwargs = _get_kwargs(
        cid=cid,
        name=name,
        match=match,
        status=status,
        before=before,
        after=after,
        limit=limit,
        meta=meta,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    cid: str | Unset = UNSET,
    name: str | Unset = UNSET,
    match: ListPinsMatch | Unset = "exact",
    status: str | Unset = "pinned",
    before: str | Unset = UNSET,
    after: str | Unset = UNSET,
    limit: int | Unset = 10,
    meta: str | Unset = UNSET,
) -> PinError | PinResults | None:
    """List the key’s pin requests

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        cid (str | Unset):
        name (str | Unset):
        match (ListPinsMatch | Unset):  Default: 'exact'.
        status (str | Unset):  Default: 'pinned'.
        before (str | Unset):
        after (str | Unset):
        limit (int | Unset):  Default: 10.
        meta (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PinError | PinResults
    """

    return sync_detailed(
        client=client,
        cid=cid,
        name=name,
        match=match,
        status=status,
        before=before,
        after=after,
        limit=limit,
        meta=meta,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cid: str | Unset = UNSET,
    name: str | Unset = UNSET,
    match: ListPinsMatch | Unset = "exact",
    status: str | Unset = "pinned",
    before: str | Unset = UNSET,
    after: str | Unset = UNSET,
    limit: int | Unset = 10,
    meta: str | Unset = UNSET,
) -> Response[PinError | PinResults]:
    """List the key’s pin requests

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        cid (str | Unset):
        name (str | Unset):
        match (ListPinsMatch | Unset):  Default: 'exact'.
        status (str | Unset):  Default: 'pinned'.
        before (str | Unset):
        after (str | Unset):
        limit (int | Unset):  Default: 10.
        meta (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PinError | PinResults]
    """

    kwargs = _get_kwargs(
        cid=cid,
        name=name,
        match=match,
        status=status,
        before=before,
        after=after,
        limit=limit,
        meta=meta,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cid: str | Unset = UNSET,
    name: str | Unset = UNSET,
    match: ListPinsMatch | Unset = "exact",
    status: str | Unset = "pinned",
    before: str | Unset = UNSET,
    after: str | Unset = UNSET,
    limit: int | Unset = 10,
    meta: str | Unset = UNSET,
) -> PinError | PinResults | None:
    """List the key’s pin requests

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        cid (str | Unset):
        name (str | Unset):
        match (ListPinsMatch | Unset):  Default: 'exact'.
        status (str | Unset):  Default: 'pinned'.
        before (str | Unset):
        after (str | Unset):
        limit (int | Unset):  Default: 10.
        meta (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PinError | PinResults
    """

    return (
        await asyncio_detailed(
            client=client,
            cid=cid,
            name=name,
            match=match,
            status=status,
            before=before,
            after=after,
            limit=limit,
            meta=meta,
        )
    ).parsed
