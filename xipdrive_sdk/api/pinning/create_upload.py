from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.create_upload import CreateUpload
from ...models.upload import Upload
from ...types import Response


def _get_kwargs(
    *,
    body: CreateUpload,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/uploads",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Upload | None:
    if response.status_code == 201:
        response_201 = Upload.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = APIError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = APIError.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = APIError.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = APIError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = APIError.from_dict(response.json())

        return response_404

    if response.status_code == 413:
        response_413 = APIError.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = APIError.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = APIError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = APIError.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = APIError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIError | Upload]:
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
    body: CreateUpload,
    idempotency_key: str,
) -> Response[APIError | Upload]:
    """Open an upload

     A file to upload into the key's folder or space. Send each part's bytes in one `PUT` to its URL and
    keep the `ETag` the `PUT` answers. Every part is `part_size_bytes` long but the last, which takes
    the rest. The answer signs the first 100 parts; `signUploadParts` signs the others. A file that
    could never be pinned is refused here.

    Scope: `pins`.

    Args:
        idempotency_key (str):
        body (CreateUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Upload]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateUpload,
    idempotency_key: str,
) -> APIError | Upload | None:
    """Open an upload

     A file to upload into the key's folder or space. Send each part's bytes in one `PUT` to its URL and
    keep the `ETag` the `PUT` answers. Every part is `part_size_bytes` long but the last, which takes
    the rest. The answer signs the first 100 parts; `signUploadParts` signs the others. A file that
    could never be pinned is refused here.

    Scope: `pins`.

    Args:
        idempotency_key (str):
        body (CreateUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Upload
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateUpload,
    idempotency_key: str,
) -> Response[APIError | Upload]:
    """Open an upload

     A file to upload into the key's folder or space. Send each part's bytes in one `PUT` to its URL and
    keep the `ETag` the `PUT` answers. Every part is `part_size_bytes` long but the last, which takes
    the rest. The answer signs the first 100 parts; `signUploadParts` signs the others. A file that
    could never be pinned is refused here.

    Scope: `pins`.

    Args:
        idempotency_key (str):
        body (CreateUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Upload]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateUpload,
    idempotency_key: str,
) -> APIError | Upload | None:
    """Open an upload

     A file to upload into the key's folder or space. Send each part's bytes in one `PUT` to its URL and
    keep the `ETag` the `PUT` answers. Every part is `part_size_bytes` long but the last, which takes
    the rest. The answer signs the first 100 parts; `signUploadParts` signs the others. A file that
    could never be pinned is refused here.

    Scope: `pins`.

    Args:
        idempotency_key (str):
        body (CreateUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Upload
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
