from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.events import Events
from ...models.list_events_type import ListEventsType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    type_: ListEventsType | Unset = UNSET,
    created_at_gte: str | Unset = UNSET,
    created_at_lt: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["starting_after"] = starting_after

    params["ending_before"] = ending_before

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    params["created_at_gte"] = created_at_gte

    params["created_at_lt"] = created_at_lt

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Events | None:
    if response.status_code == 200:
        response_200 = Events.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = APIError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIError | Events]:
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
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    type_: ListEventsType | Unset = UNSET,
    created_at_gte: str | Unset = UNSET,
    created_at_lt: str | Unset = UNSET,
) -> Response[APIError | Events]:
    """List the team's events

     The team's events of the last 30 days, as its endpoints were sent them, the oldest first, a page at
    a time: of one type, and made within the instants, where the query names them. A receiver that was
    down reads on from the last event it processed. A page can hold fewer than `limit` events while more
    follow it.

    Scope: `events`.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        ending_before (str | Unset):
        type_ (ListEventsType | Unset):
        created_at_gte (str | Unset):
        created_at_lt (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Events]
    """

    kwargs = _get_kwargs(
        limit=limit,
        starting_after=starting_after,
        ending_before=ending_before,
        type_=type_,
        created_at_gte=created_at_gte,
        created_at_lt=created_at_lt,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    type_: ListEventsType | Unset = UNSET,
    created_at_gte: str | Unset = UNSET,
    created_at_lt: str | Unset = UNSET,
) -> APIError | Events | None:
    """List the team's events

     The team's events of the last 30 days, as its endpoints were sent them, the oldest first, a page at
    a time: of one type, and made within the instants, where the query names them. A receiver that was
    down reads on from the last event it processed. A page can hold fewer than `limit` events while more
    follow it.

    Scope: `events`.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        ending_before (str | Unset):
        type_ (ListEventsType | Unset):
        created_at_gte (str | Unset):
        created_at_lt (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Events
    """

    return sync_detailed(
        client=client,
        limit=limit,
        starting_after=starting_after,
        ending_before=ending_before,
        type_=type_,
        created_at_gte=created_at_gte,
        created_at_lt=created_at_lt,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    type_: ListEventsType | Unset = UNSET,
    created_at_gte: str | Unset = UNSET,
    created_at_lt: str | Unset = UNSET,
) -> Response[APIError | Events]:
    """List the team's events

     The team's events of the last 30 days, as its endpoints were sent them, the oldest first, a page at
    a time: of one type, and made within the instants, where the query names them. A receiver that was
    down reads on from the last event it processed. A page can hold fewer than `limit` events while more
    follow it.

    Scope: `events`.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        ending_before (str | Unset):
        type_ (ListEventsType | Unset):
        created_at_gte (str | Unset):
        created_at_lt (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Events]
    """

    kwargs = _get_kwargs(
        limit=limit,
        starting_after=starting_after,
        ending_before=ending_before,
        type_=type_,
        created_at_gte=created_at_gte,
        created_at_lt=created_at_lt,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    type_: ListEventsType | Unset = UNSET,
    created_at_gte: str | Unset = UNSET,
    created_at_lt: str | Unset = UNSET,
) -> APIError | Events | None:
    """List the team's events

     The team's events of the last 30 days, as its endpoints were sent them, the oldest first, a page at
    a time: of one type, and made within the instants, where the query names them. A receiver that was
    down reads on from the last event it processed. A page can hold fewer than `limit` events while more
    follow it.

    Scope: `events`.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        ending_before (str | Unset):
        type_ (ListEventsType | Unset):
        created_at_gte (str | Unset):
        created_at_lt (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Events
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            starting_after=starting_after,
            ending_before=ending_before,
            type_=type_,
            created_at_gte=created_at_gte,
            created_at_lt=created_at_lt,
        )
    ).parsed
