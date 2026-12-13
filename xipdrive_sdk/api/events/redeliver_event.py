from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.redeliver_event import RedeliverEvent
from ...models.space_changed_event import SpaceChangedEvent
from ...models.webhook_test_event import WebhookTestEvent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    event_id: str,
    *,
    body: RedeliverEvent | Unset = UNSET,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/events/{event_id}/redeliver".format(
            event_id=quote(str(event_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | SpaceChangedEvent | WebhookTestEvent | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> SpaceChangedEvent | WebhookTestEvent:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_event_type_0 = SpaceChangedEvent.from_dict(data)

                return componentsschemas_event_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_event_type_1 = WebhookTestEvent.from_dict(data)

            return componentsschemas_event_type_1

        response_200 = _parse_response_200(response.json())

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

    if response.status_code == 503:
        response_503 = APIError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIError | SpaceChangedEvent | WebhookTestEvent]:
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
    event_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RedeliverEvent | Unset = UNSET,
    idempotency_key: str,
) -> Response[APIError | SpaceChangedEvent | WebhookTestEvent]:
    """Deliver an event again

     One of the team's events of the last 30 days, delivered again to the endpoint `webhook_endpoint_id`
    names, or to every endpoint the team keeps enabled: each is owed it afresh, from its first attempt.
    Answers the event. An endpoint that is off, or a team with none on, is `409
    webhook_endpoint_disabled`.

    Scope: `events`.

    Args:
        event_id (str):
        idempotency_key (str):
        body (RedeliverEvent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | SpaceChangedEvent | WebhookTestEvent]
    """

    kwargs = _get_kwargs(
        event_id=event_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    event_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RedeliverEvent | Unset = UNSET,
    idempotency_key: str,
) -> APIError | SpaceChangedEvent | WebhookTestEvent | None:
    """Deliver an event again

     One of the team's events of the last 30 days, delivered again to the endpoint `webhook_endpoint_id`
    names, or to every endpoint the team keeps enabled: each is owed it afresh, from its first attempt.
    Answers the event. An endpoint that is off, or a team with none on, is `409
    webhook_endpoint_disabled`.

    Scope: `events`.

    Args:
        event_id (str):
        idempotency_key (str):
        body (RedeliverEvent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | SpaceChangedEvent | WebhookTestEvent
    """

    return sync_detailed(
        event_id=event_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    event_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RedeliverEvent | Unset = UNSET,
    idempotency_key: str,
) -> Response[APIError | SpaceChangedEvent | WebhookTestEvent]:
    """Deliver an event again

     One of the team's events of the last 30 days, delivered again to the endpoint `webhook_endpoint_id`
    names, or to every endpoint the team keeps enabled: each is owed it afresh, from its first attempt.
    Answers the event. An endpoint that is off, or a team with none on, is `409
    webhook_endpoint_disabled`.

    Scope: `events`.

    Args:
        event_id (str):
        idempotency_key (str):
        body (RedeliverEvent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | SpaceChangedEvent | WebhookTestEvent]
    """

    kwargs = _get_kwargs(
        event_id=event_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    event_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RedeliverEvent | Unset = UNSET,
    idempotency_key: str,
) -> APIError | SpaceChangedEvent | WebhookTestEvent | None:
    """Deliver an event again

     One of the team's events of the last 30 days, delivered again to the endpoint `webhook_endpoint_id`
    names, or to every endpoint the team keeps enabled: each is owed it afresh, from its first attempt.
    Answers the event. An endpoint that is off, or a team with none on, is `409
    webhook_endpoint_disabled`.

    Scope: `events`.

    Args:
        event_id (str):
        idempotency_key (str):
        body (RedeliverEvent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | SpaceChangedEvent | WebhookTestEvent
    """

    return (
        await asyncio_detailed(
            event_id=event_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
