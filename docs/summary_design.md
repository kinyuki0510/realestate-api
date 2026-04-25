# Summary エンドポイント 設計

## 概要

`POST /summary` — ユーザーの自然言語クエリを受け取り、ClaudeがDBからデータを取得して分析サマリーを返す。

---

## フロー

```
クライアント
    │
    │  POST /summary
    │  { "query": "東京都2023年の平均取引価格" }
    │  Authorization: Bearer ...
    ▼
SummaryRouter
    │
    ▼
SummaryUsecase
    ├─ 1. スキーマ情報 + ユーザークエリ を Claudeに送信
    │       └─ Tool: execute_sql(sql: str)
    ├─ 2. ClaudeがSQLを生成してToolを呼び出す
    ├─ 3. TradeRepository.execute_query(sql) でDB実行
    ├─ 4. 結果をClaudeに返す
    └─ 5. Claudeが日本語サマリーを生成して返却
```

---

## Claudeへ渡すコンテキスト

```
あなたは不動産取引データの分析アシスタントです。
以下のテーブルに対してSQLを発行できます。

テーブル名: trades
カラム:
  - prefecture (文字列): 都道府県名 例: 東京都
  - municipality (文字列): 市区町村名 例: 中央区
  - trade_price (整数): 取引価格（総額）
  - period (文字列): 取引時点 例: 2023年第1四半期
  - type (文字列): 取引の種類 例: 宅地(土地と建物)
  - area (整数): 面積（平方メートル）
  ...

ユーザーの質問: {query}
```

---

## Tool定義

```python
{
    "name": "execute_sql",
    "description": "SELECT文を実行してデータを取得する",
    "input_schema": {
        "type": "object",
        "properties": {
            "sql": {"type": "string", "description": "実行するSELECT文"}
        },
        "required": ["sql"]
    }
}
```

---

## セキュリティ

| リスク | 対策 |
|---|---|
| SQLインジェクション | SELECT文のみ許可（先頭チェック） |
| 意図しないDML | SELECT以外を受け取ったら拒否してClaudeに再生成を要求 |
| 過大なデータ取得 | LIMIT上限を強制付与 |

---

## レスポンス

```json
{
  "summary": "東京都の2023年の平均取引価格は...",
  "sql": "SELECT AVG(trade_price) FROM trades WHERE ..."
}
```

---

## 実装対象

| レイヤー | ファイル | 内容 |
|---|---|---|
| router | `routers/summary_router.py` | `GET /summary` |
| usecase | `usecases/summary_usecase.py` | Claude呼び出し・Tool実行 |
| repository | `repositories/trade_repository.py` | SELECT実行 |
| schema | `schemas/summary.py` | リクエスト・レスポンス |

---

## 未決事項

- `query` の長さ制限
- SQL実行タイムアウト
- Claudeモデル選定（Haiku / Sonnet）
