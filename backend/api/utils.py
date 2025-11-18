from fastapi import HTTPException

from starlette import status

from api.log import logger
from typing import NoReturn
import datetime


def now():
    return datetime.datetime.now(datetime.UTC).replace(tzinfo=None)


def http_error(
    message: str,
    status_code=status.HTTP_400_BAD_REQUEST,
    type="input_error",
    field=None,
    input=None,
    headers=None,
) -> NoReturn:
    """
    Raise a standardized HTTP error that matches FastAPI's ValidationException structure.
    """
    logger.warning(
        f"HTTP error: {message}", field=field, status_code=status_code, input=input
    )
    raise HTTPException(
        status_code=status_code,
        detail=[{"type": type, "field": field, "msg": message, "input": input}],
        headers=headers,
    )
