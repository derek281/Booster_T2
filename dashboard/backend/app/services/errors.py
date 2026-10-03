"""Common API error (Stage 06).

Services raise ``ApiProblem`` (or a domain subclass) and stay free of FastAPI.
``app.api.errors`` turns it into ``{"detail": ApiErrorBody}`` with the HTTP
status fixed by ``ERROR_STATUS``.
"""

from __future__ import annotations

from typing import Any, Optional

from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, ErrorCode


class ApiProblem(Exception):
    def __init__(
        self,
        code: ErrorCode,
        message: str,
        *,
        robot_id: Optional[str] = None,
        details: Optional[dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.robot_id = robot_id
        self.details = details

    @property
    def status_code(self) -> int:
        return ERROR_STATUS[self.code]

    def body(self) -> ApiErrorBody:
        return ApiErrorBody(
            code=self.code,
            message=self.message,
            robot_id=self.robot_id,
            retryable=self.code in RETRYABLE_CODES,
            details=self.details,
        )
