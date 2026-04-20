# Chat エンドポイント設計

## 概要

会話履歴をDBに永続化し、複数ターンの対話を可能にするエンドポイント。
`/summary` との違いは「セッションをまたいで文脈を保持する」点。

---

## エンドポイント

| メソッド | パス | 説明 | 認証 |
|---|---|---|---|
| POST | `/api/chat` | メッセージ送信・AI応答取得 | 必要 |
| GET | `/api/chat/history` | 会話履歴取得 | 必要 |

---

## DBスキーマ

### chat_sessions

| カラム | 型 | 内容 |
|---|---|---|
| id | INTEGER | セッションID（PK） |
| user_id | INTEGER | ユーザーID（FK: users.id） |
| created_at | TIMESTAMP | 作成日時 |
| updated_at | TIMESTAMP | 更新日時 |

### chat_messages

| カラム | 型 | 内容 |
|---|---|---|
| id | INTEGER | メッセージID（PK） |
| session_id | INTEGER | セッションID（FK: chat_sessions.id） |
| role | VARCHAR | `human` or `ai`（SDK非依存） |
| content | TEXT | メッセージ本文 |
| created_at | TIMESTAMP | 作成日時 |

---

## リクエスト / レスポンス

### POST /api/chat

**Request**
```json
{
  "session_id": 1,      // 省略時は新規セッション作成
  "message": "東京都の取引傾向を教えて"
}
```

**Response**
```json
{
  "session_id": 1,
  "message": "東京都では...",
  "sql": "SELECT ..."
}
```

### GET /api/chat/history

**Query params:** `session_id=1`

**Response**
```json
{
  "session_id": 1,
  "messages": [
    { "role": "user", "content": "東京都の取引傾向を教えて", "created_at": "..." },
    { "role": "assistant", "content": "東京都では...", "created_at": "..." }
  ]
}
```

---

## 処理フロー（POST /api/chat）

```
1. session_id なし → chat_sessions に新規レコード作成
2. session_id あり → user_id が一致するか確認（他人のセッション禁止）
3. chat_messages から該当セッションの履歴を取得
4. 履歴 + 新規メッセージを Anthropic に送信（summary と同じ tool use ループ）
5. user メッセージ・assistant メッセージを chat_messages に保存
6. レスポンス返却
```

---

## summary との差分

| 観点 | summary | chat |
|---|---|---|
| 履歴 | リクエスト内で完結 | DBに永続化 |
| セッション | なし | あり |
| 認可 | JWT検証のみ | JWT検証 + セッション所有者確認 |

---

## 実装タスク

1. `chat_sessions` / `chat_messages` モデル追加
2. マイグレーション作成
3. `ChatRepository`（セッション・メッセージのCRUD）
4. `ChatUsecase`（履歴ロード → Anthropic 呼び出し → 保存）
5. `chat_router` 追加
6. `main.py` にルーター登録
7. テスト追加
