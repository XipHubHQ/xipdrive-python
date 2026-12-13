from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.publication import Publication
from ...types import Response


def _get_kwargs(
    publication_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/publications/{publication_id}".format(
            publication_id=quote(str(publication_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Publication | None:
    if response.status_code == 200:
        response_200 = Publication.from_dict(response.json())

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
) -> Response[APIError | Publication]:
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
    publication_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[APIError | Publication]:
    """Read a publication

     A publication this key made. Ask until its `state` is `live`, when `ipfs_url` and `https_url` carry
    its address. A file the virus check does not find clean is never pinned: its publication ends, and
    `scan` says why.

    Scope: `pins`.

    Args:
        publication_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Publication]
    """

    kwargs = _get_kwargs(
        publication_id=publication_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    publication_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> APIError | Publication | None:
    """Read a publication

     A publication this key made. Ask until its `state` is `live`, when `ipfs_url` and `https_url` carry
    its address. A file the virus check does not find clean is never pinned: its publication ends, and
    `scan` says why.

    Scope: `pins`.

    Args:
        publication_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Publication
    """

    return sync_detailed(
        publication_id=publication_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    publication_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[APIError | Publication]:
    """Read a publication

     A publication this key made. Ask until its `state` is `live`, when `ipfs_url` and `https_url` carry
    its address. A file the virus check does not find clean is never pinned: its publication ends, and
    `scan` says why.

    Scope: `pins`.

    Args:
        publication_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Publication]
    """

    kwargs = _get_kwargs(
        publication_id=publication_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    publication_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> APIError | Publication | None:
    """Read a publication

     A publication this key made. Ask until its `state` is `live`, when `ipfs_url` and `https_url` carry
    its address. A file the virus check does not find clean is never pinned: its publication ends, and
    `scan` says why.

    Scope: `pins`.

    Args:
        publication_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Publication
    """

    return (
        await asyncio_detailed(
            publication_id=publication_id,
            client=client,
        )
    ).parsed
