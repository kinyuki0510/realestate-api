# realestate-api Overview

## コンセプト

国土交通省の不動産取引価格オープンデータをDBに取り込み、地域・期間を指定してAgentが分析サマリーを返すAPI。

## 目的

Python + Docker + FastAPI + 認証の実務スキル習得。Anthropic SDKを組み込む。

## 技術スタック

| カテゴリ          | 採用技術                             |
| ----------------- | ------------------------------------ |
| Webフレームワーク | FastAPI + uvicorn                    |
| DB                | PostgreSQL（Docker）                 |
| ORM / Migration   | SQLAlchemy + Alembic                 |
| 認証              | JWT（python-jose + passlib[bcrypt]） |
| AI                | Anthropic SDK（未実装）              |
| テスト            | pytest + pytest-asyncio（未実装）    |

## エンドポイント

| メソッド | パス                    | 説明                                          | 認証 | 状態   |
| -------- | ----------------------- | --------------------------------------------- | ---- | ------ |
| POST     | `/auth/register`        | ユーザー登録                                  | 不要 | 実装済 |
| POST     | `/auth/login`           | JWT取得                                       | 不要 | 実装済 |
| GET      | `/api/users/{user_id}`  | ユーザー取得（ID）                            | 必要 | 実装済 |
| GET      | `/api/users`            | ユーザー取得（email）                         | 必要 | 実装済 |
| POST     | `/chat`                 | Agentにメッセージ送信                         | 必要 | 未実装 |
| GET      | `/chat/history`         | 会話履歴取得                                  | 必要 | 未実装 |
| GET      | `/summary`              | 地域・期間を指定してAgentが分析サマリーを返す | 必要 | 未実装 |

## データ

- **ソース:** 国土交通省 不動産取引価格データ（オープンデータ）
- **サイズ:** 100MB未満

## アーキテクチャ

レイヤードアーキテクチャを採用。

```
routers → usecases → repositories → DB
```

- **routers:** HTTPの入出力、認証チェック
- **usecases:** ビジネスロジック
- **repositories:** DBアクセス
- **schemas:** レイヤー間のデータ受け渡し（Pydantic）
- **dependencies:** FastAPI の Depends 用関数（JWT検証）
- **exceptions:** AppError 基底クラスと独自例外

## ディレクトリ構成

```
realestate-api/
├── src/
│   ├── app/
│   │   ├── routers/
│   │   ├── usecases/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── dependencies/
│   │   └── migration/
│   ├── .env.poc
│   ├── Makefile
│   └── docker-compose.yml
└── docs/
    └── overview.md
```
