from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.sign_upload_parts import SignUploadParts
from ...models.upload_part_urls import UploadPartUrls
from ...types import Response


def _get_kwargs(
    upload_id: str,
    *,
    body: SignUploadParts,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/file-uploads/{upload_id}/parts".format(
            upload_id=quote(str(upload_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | UploadPartUrls | None:
    if response.status_code == 200:
        response_200 = UploadPartUrls.from_dict(response.json())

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
) -> Response[APIError | UploadPartUrls]:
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
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SignUploadParts,
    idempotency_key: str,
) -> Response[APIError | UploadPartUrls]:
    """Sign file part URLs

     A URL for each part named, each working for 15 minutes. The same request sent again is answered with
    new URLs. Each call keeps the upload for 24 hours from then. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (SignUploadParts):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | UploadPartUrls]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SignUploadParts,
    idempotency_key: str,
) -> APIError | UploadPartUrls | None:
    """Sign file part URLs

     A URL for each part named, each working for 15 minutes. The same request sent again is answered with
    new URLs. Each call keeps the upload for 24 hours from then. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (SignUploadParts):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | UploadPartUrls
    """

    return sync_detailed(
        upload_id=upload_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SignUploadParts,
    idempotency_key: str,
) -> Response[APIError | UploadPartUrls]:
    """Sign file part URLs

     A URL for each part named, each working for 15 minutes. The same request sent again is answered with
    new URLs. Each call keeps the upload for 24 hours from then. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (SignUploadParts):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | UploadPartUrls]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SignUploadParts,
    idempotency_key: str,
) -> APIError | UploadPartUrls | None:
    """Sign file part URLs

     A URL for each part named, each working for 15 minutes. The same request sent again is answered with
    new URLs. Each call keeps the upload for 24 hours from then. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (SignUploadParts):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | UploadPartUrls
    """

    return (
        await asyncio_detailed(
            upload_id=upload_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
