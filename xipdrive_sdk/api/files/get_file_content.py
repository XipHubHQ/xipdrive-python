from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.get_file_content_acknowledge_unscannable import (
    GetFileContentAcknowledgeUnscannable,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    file_id: str,
    *,
    acknowledge_unscannable: GetFileContentAcknowledgeUnscannable | Unset = "false",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_acknowledge_unscannable: str | Unset = UNSET
    if not isinstance(acknowledge_unscannable, Unset):
        json_acknowledge_unscannable = acknowledge_unscannable

    params["acknowledge_unscannable"] = json_acknowledge_unscannable

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/files/{file_id}/content".format(
            file_id=quote(str(file_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Any | None:
    if response.status_code == 302:
        # The redirect's address is the answer: without one there is nothing to read.
        if not response.headers.get("location"):
            raise errors.UnreadableAnswer(response.status_code)
        response_302 = cast(Any, None)
        return response_302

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

    if response.status_code == 409:
        response_409 = APIError.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = APIError.from_dict(response.json())

        return response_422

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
) -> Response[APIError | Any]:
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
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    acknowledge_unscannable: GetFileContentAcknowledgeUnscannable | Unset = "false",
) -> Response[APIError | Any]:
    """Download a file's content

     A file's current version, for a key given it as a downloader: answered `302 Found`, `Location` a
    signed address of the content that works for 15 minutes and needs no key. A file the virus scanner
    found infected, or has not checked yet, does not download; one it could not check downloads with
    `acknowledge_unscannable=true`.

    Scope: `files`.

    Args:
        file_id (str):
        acknowledge_unscannable (GetFileContentAcknowledgeUnscannable | Unset):  Default: 'false'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Any]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        acknowledge_unscannable=acknowledge_unscannable,
    )

    try:
        response = client.get_httpx_client().request(
            **kwargs,
        )
    except httpx.RemoteProtocolError as error:
        # httpx parses a redirect's Location even where it doesn't follow it, and its error quotes
        # it: that address opens the file. Any other error of the transport's is raised as it is.
        if not isinstance(error.__context__, httpx.InvalidURL):
            raise
    else:
        return _build_response(client=client, response=response)
    raise errors.UnreadableAnswer()


def sync(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    acknowledge_unscannable: GetFileContentAcknowledgeUnscannable | Unset = "false",
) -> APIError | Any | None:
    """Download a file's content

     A file's current version, for a key given it as a downloader: answered `302 Found`, `Location` a
    signed address of the content that works for 15 minutes and needs no key. A file the virus scanner
    found infected, or has not checked yet, does not download; one it could not check downloads with
    `acknowledge_unscannable=true`.

    Scope: `files`.

    Args:
        file_id (str):
        acknowledge_unscannable (GetFileContentAcknowledgeUnscannable | Unset):  Default: 'false'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Any
    """

    return sync_detailed(
        file_id=file_id,
        client=client,
        acknowledge_unscannable=acknowledge_unscannable,
    ).parsed


async def asyncio_detailed(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    acknowledge_unscannable: GetFileContentAcknowledgeUnscannable | Unset = "false",
) -> Response[APIError | Any]:
    """Download a file's content

     A file's current version, for a key given it as a downloader: answered `302 Found`, `Location` a
    signed address of the content that works for 15 minutes and needs no key. A file the virus scanner
    found infected, or has not checked yet, does not download; one it could not check downloads with
    `acknowledge_unscannable=true`.

    Scope: `files`.

    Args:
        file_id (str):
        acknowledge_unscannable (GetFileContentAcknowledgeUnscannable | Unset):  Default: 'false'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Any]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        acknowledge_unscannable=acknowledge_unscannable,
    )

    try:
        response = await client.get_async_httpx_client().request(**kwargs)
    except httpx.RemoteProtocolError as error:
        # httpx parses a redirect's Location even where it doesn't follow it, and its error quotes
        # it: that address opens the file. Any other error of the transport's is raised as it is.
        if not isinstance(error.__context__, httpx.InvalidURL):
            raise
    else:
        return _build_response(client=client, response=response)
    raise errors.UnreadableAnswer()


async def asyncio(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    acknowledge_unscannable: GetFileContentAcknowledgeUnscannable | Unset = "false",
) -> APIError | Any | None:
    """Download a file's content

     A file's current version, for a key given it as a downloader: answered `302 Found`, `Location` a
    signed address of the content that works for 15 minutes and needs no key. A file the virus scanner
    found infected, or has not checked yet, does not download; one it could not check downloads with
    `acknowledge_unscannable=true`.

    Scope: `files`.

    Args:
        file_id (str):
        acknowledge_unscannable (GetFileContentAcknowledgeUnscannable | Unset):  Default: 'false'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Any
    """

    return (
        await asyncio_detailed(
            file_id=file_id,
            client=client,
            acknowledge_unscannable=acknowledge_unscannable,
        )
    ).parsed
