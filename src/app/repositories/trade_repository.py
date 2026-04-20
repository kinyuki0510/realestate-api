from fastapi import Depends
from sqlalchemy import text

from .session_manager import SessionManager, get_session_manager
from ..exceptions import AppError


class InvalidSQLError(AppError):
    pass


class TradeRepository:
    _MAX_LIMIT = 1000

    def __init__(self, session_manager: SessionManager):
        self._session_manager = session_manager

    def execute_query(self, sql: str) -> list[dict]:
        normalized = sql.strip().upper()
        if not normalized.startswith("SELECT"):
            raise InvalidSQLError("Only SELECT statements are allowed")

        if "LIMIT" not in normalized:
            sql = f"{sql.rstrip(';')} LIMIT {self._MAX_LIMIT}"

        with self._session_manager.get_session() as session:
            result = session.execute(text(sql))
            return [dict(row._mapping) for row in result]


def get_trade_repository(
    session_manager: SessionManager = Depends(get_session_manager),
) -> TradeRepository:
    return TradeRepository(session_manager)
