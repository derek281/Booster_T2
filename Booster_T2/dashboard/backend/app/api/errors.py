"""Common error responses (Stage 06).

Every API failure is ``{"detail": ApiErrorBody}``:

* ``ApiProblem`` (and its domain subclasses) from the services;
* request validation errors, as ``INVALID_REQUEST`` without echoing the raw
  input (NaN/inf input would not serialize and turn a 422 into a 500);
* any other HTTP error (unknown path, wrong method), wrapped with a code
  derived from its status.

The local-only middleware writes the same shape for its 403 (``LOCAL_ONLY``).
"""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.models.common import RETRYABLE_CODES, ApiErrorBody, ApiErrorResponse, ErrorCode
from app.services.errors import ApiProblem

# OpenAPI: the error statuses an /api route can return, all with one body.
ERROR_RESPONSES: dict[int | str, dict[str, Any]] = {
    status: {"model": ApiErrorResponse} for status in (400, 404, 409, 422, 501, 503)
}

_CODE_BY_STATUS = {404: ErrorCode.NOT_FOUND, 405: ErrorCode.METHOD_NOT_ALLOWED, 422: ErrorCode.INVALID_REQUEST}


def error_response(body: ApiErrorBody, status_code: int, headers: dict[str, str] | None = None) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"detail": body.model_dump(mode="json")},
        headers=headers,
    )


def _location(loc: Any) -> str:
    return ".".join(str(part) for part in loc)


def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiProblem)
    async def _problem(_: Request, exc: ApiProblem) -> JSONResponse:
        return error_response(exc.body(), exc.status_code)

    @app.exception_handler(RequestValidationError)
    async def _validation(_: Request, exc: RequestValidationError) -> JSONResponse:
        errors = [
            {"loc": list(err.get("loc", ())), "msg": err.get("msg", ""), "type": err.get("type", "")}
            for err in exc.errors()
        ]
        message = "; ".join(f"{_location(e['loc'])}: {e['msg']}" for e in errors) or "Invalid request"
        body = ApiErrorBody(code=ErrorCode.INVALID_REQUEST, message=message, details={"errors": errors})
        return error_response(body, 422)

    @app.exception_handler(StarletteHTTPException)
    async def _http(_: Request, exc: StarletteHTTPException) -> JSONResponse:
        code = _CODE_BY_STATUS.get(exc.status_code, ErrorCode.HTTP_ERROR)
        body = ApiErrorBody(
            code=code,
            message=exc.detail if isinstance(exc.detail, str) else "Request failed",
            retryable=code in RETRYABLE_CODES,
            details=None if code != ErrorCode.HTTP_ERROR else {"status": exc.status_code},
        )
        return error_response(body, exc.status_code, getattr(exc, "headers", None))
