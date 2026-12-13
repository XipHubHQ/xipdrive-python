from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    after: int | Unset = 0,
    limit: int | Unset = 500,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after"] = after

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/audit/events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | str | None:
    if response.status_code == 200:
        # The one answer that is text is the audit trail's lines, application/x-ndjson, or nothing
        # where the range holds none: a page in their place can't be read.
        kind = response.headers.get("content-type", "").lower()
        if response.content and not kind.startswith("application/x-ndjson"):
            raise errors.UnreadableAnswer(response.status_code)
        response_200 = response.text
        return response_200

    if response.status_code == 400:
        response_400 = APIError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = APIError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = APIError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = APIError.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = APIError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = APIError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIError | str]:
    try:
        parsed = _parse_response(client=client, response=response)
    except errors.UnreadableAnswer:
        raise
    except Exception:
        # A parser's error holds the answer, as JSONDecodeError's doc holds its whole body.
        pass
    else:
        return Response(
            status_code=HTTPStatus(response.status_code),
            content=response.content,
            headers=response.headers,
            parsed=parsed,
        )
    # Raised outside the except block, so that the parser's error is no part of this one.
    raise errors.UnreadableAnswer(response.status_code)


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = 0,
    limit: int | Unset = 500,
) -> Response[APIError | str]:
    """Read the team's audit trail

     The team's audit events after the sequence number `after`, at most `limit`, as JSON lines, each
    event chained to the one before it by its hash, and last a checkpoint of the trail's head, signed
    with the key `GET /audit/public-key` gives. A page can hold fewer than `limit` events while more
    follow it; while they do, it answers `Link` with `rel="next"`, the page after it.

    Scope: `audit`.

    Args:
        after (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | str]
    """

    kwargs = _get_kwargs(
        after=after,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = 0,
    limit: int | Unset = 500,
) -> APIError | str | None:
    """Read the team's audit trail

     The team's audit events after the sequence number `after`, at most `limit`, as JSON lines, each
    event chained to the one before it by its hash, and last a checkpoint of the trail's head, signed
    with the key `GET /audit/public-key` gives. A page can hold fewer than `limit` events while more
    follow it; while they do, it answers `Link` with `rel="next"`, the page after it.

    Scope: `audit`.

    Args:
        after (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | str
    """

    return sync_detailed(
        client=client,
        after=after,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = 0,
    limit: int | Unset = 500,
) -> Response[APIError | str]:
    """Read the team's audit trail

     The team's audit events after the sequence number `after`, at most `limit`, as JSON lines, each
    event chained to the one before it by its hash, and last a checkpoint of the trail's head, signed
    with the key `GET /audit/public-key` gives. A page can hold fewer than `limit` events while more
    follow it; while they do, it answers `Link` with `rel="next"`, the page after it.

    Scope: `audit`.

    Args:
        after (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | str]
    """

    kwargs = _get_kwargs(
        after=after,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = 0,
    limit: int | Unset = 500,
) -> APIError | str | None:
    """Read the team's audit trail

     The team's audit events after the sequence number `after`, at most `limit`, as JSON lines, each
    event chained to the one before it by its hash, and last a checkpoint of the trail's head, signed
    with the key `GET /audit/public-key` gives. A page can hold fewer than `limit` events while more
    follow it; while they do, it answers `Link` with `rel="next"`, the page after it.

    Scope: `audit`.

    Args:
        after (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | str
    """

    return (
        await asyncio_detailed(
            client=client,
            after=after,
            limit=limit,
        )
    ).parsed
