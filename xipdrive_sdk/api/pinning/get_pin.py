from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pin_error import PinError
from ...models.pin_request import PinRequest
from ...types import Response


def _get_kwargs(
    requestid: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/pins/{requestid}".format(
            requestid=quote(str(requestid), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PinError | PinRequest | None:
    if response.status_code == 200:
        response_200 = PinRequest.from_dict(response.json())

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
) -> Response[PinError | PinRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    requestid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PinError | PinRequest]:
    """Get a pin request

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        requestid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PinError | PinRequest]
    """

    kwargs = _get_kwargs(
        requestid=requestid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    requestid: str,
    *,
    client: AuthenticatedClient | Client,
) -> PinError | PinRequest | None:
    """Get a pin request

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        requestid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PinError | PinRequest
    """

    return sync_detailed(
        requestid=requestid,
        client=client,
    ).parsed


async def asyncio_detailed(
    requestid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PinError | PinRequest]:
    """Get a pin request

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        requestid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PinError | PinRequest]
    """

    kwargs = _get_kwargs(
        requestid=requestid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    requestid: str,
    *,
    client: AuthenticatedClient | Client,
) -> PinError | PinRequest | None:
    """Get a pin request

     The IPFS Pinning Service API.

    Scope: `pins`.

    Args:
        requestid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PinError | PinRequest
    """

    return (
        await asyncio_detailed(
            requestid=requestid,
            client=client,
        )
    ).parsed
