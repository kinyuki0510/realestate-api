import json

from anthropic.types import MessageParam, ToolParam
from fastapi import Depends

from ..clients.anthropic_client import AnthropicClient, get_anthropic_client
from ..repositories.trade_repository import TradeRepository, get_trade_repository
from ..schemas.summary import SummaryRequest, SummaryResponse

_SYSTEM = """あなたは不動産取引データの分析アシスタントです。
以下のテーブルに対してSQLを発行できます。

テーブル名: trades
カラム:
  - prefecture (文字列): 都道府県名 例: 東京都
  - municipality (文字列): 市区町村名 例: 中央区
  - trade_price (整数): 取引価格（総額）
  - period (文字列): 取引時点 例: 2023年第1四半期
  - type (文字列): 取引の種類 例: 宅地(土地と建物)
  - area (整数): 面積（平方メートル）
  - unit_price (整数): 取引価格（平方メートル単価）
  - nearest_station (文字列): 最寄駅名
  - nearest_station_distance (文字列): 最寄駅距離（分）
  - floor_plan (文字列): 間取り
  - structure (文字列): 建物の構造
  - building_year (文字列): 建築年 例: 1972年
  - city_planning (文字列): 都市計画
  - coverage_ratio (整数): 建蔽率（%）
  - floor_area_ratio (整数): 容積率（%）

execute_sqlツールでSELECT文を実行し、結果をもとに日本語でサマリーを作成してください。"""

_TOOLS: list[ToolParam] = [
    {
        "name": "execute_sql",
        "description": "SELECT文を実行してデータを取得する",
        "input_schema": {
            "type": "object",
            "properties": {
                "sql": {"type": "string", "description": "実行するSELECT文"}
            },
            "required": ["sql"],
        },
    }
]


class SummaryUsecase:
    def __init__(
        self, anthropic_client: AnthropicClient, trade_repository: TradeRepository
    ):
        self._anthropic_client = anthropic_client
        self._trade_repository = trade_repository

    def summarize(self, request: SummaryRequest) -> SummaryResponse:
        messages: list[MessageParam] = [{"role": "user", "content": request.query}]
        executed_sql = ""

        while True:
            response = self._anthropic_client.send(messages, _TOOLS, _SYSTEM)

            if response.stop_reason == "tool_use":
                tool_use = next(b for b in response.content if b.type == "tool_use")
                sql = str(tool_use.input["sql"])
                executed_sql = sql
                rows = self._trade_repository.execute_query(sql)

                messages.append({"role": "assistant", "content": response.content})
                messages.append(
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use.id,
                                "content": json.dumps(
                                    rows, ensure_ascii=False, default=str
                                ),
                            }
                        ],
                    }
                )
            else:
                summary = next(b for b in response.content if b.type == "text").text
                return SummaryResponse(summary=summary, sql=executed_sql)


def get_summary_usecase(
    anthropic_client: AnthropicClient = Depends(get_anthropic_client),
    trade_repository: TradeRepository = Depends(get_trade_repository),
) -> SummaryUsecase:
    return SummaryUsecase(anthropic_client, trade_repository)
