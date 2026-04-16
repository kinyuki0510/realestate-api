- DockerでpostgreSQLを立てて、DBに国土交通省の不動産取引価格オープンデータを取り込む。

## カラム名対応表

| タグ名（仕様） | カラム名（DB） |
|---|---|
| Type | type |
| Region | region |
| MunicipalityCode | municipality_code |
| Prefecture | prefecture |
| Municipality | municipality |
| DistrictName | district_name |
| TradePrice | trade_price |
| PricePerUnit | price_per_unit |
| （最寄駅：名称） | nearest_station |
| （最寄駅：距離（分）） | nearest_station_distance |
| FloorPlan | floor_plan |
| Area | area |
| UnitPrice | unit_price |
| LandShape | land_shape |
| Frontage | frontage |
| TotalFloorArea | total_floor_area |
| BuildingYear | building_year |
| Structure | structure |
| Use | use |
| Purpose | purpose |
| Direction | direction |
| Classification | classification |
| Breadth | breadth |
| CityPlanning | city_planning |
| CoverageRatio | coverage_ratio |
| FloorAreaRatio | floor_area_ratio |
| Period | period |
| Renovation | renovation |
| Remarks | remarks |
| PriceCategory | price_category |
| DistrictCode | district_code |

## カラム仕様

| タグ名 | 内容 | データ型 | データ例 | 備考 |
|---|---|---|---|---|
| Type | 取引の種類 | 文字列型 | 宅地(土地と建物) | ※２ |
| Region | 地域 | 文字列型 | 商業地 | ※２ |
| MunicipalityCode | 市区町村コード | 文字列型 | 13102 | |
| Prefecture | 都道府県名 | 文字列型 | 東京都 | ※２ |
| Municipality | 市区町村名 | 文字列型 | 中央区 | ※２ |
| DistrictName | 地区名 | 文字列型 | 日本橋小網町 | ※２ |
| TradePrice | 取引価格（総額） | 文字列型 | 85000000 | |
| PricePerUnit | 坪単価 | 文字列型 | | |
| FloorPlan | 間取り | 文字列型 | | ※２ |
| Area | 面積（平方メートル） | 文字列型 | 80 | |
| UnitPrice | 取引価格（平方メートル単価） | 文字列型 | | |
| LandShape | 土地の形状 | 文字列型 | 不整形 | ※２ |
| Frontage | 間口 | 文字列型 | 6 | |
| TotalFloorArea | 延床面積（平方メートル） | 文字列型 | 240 | |
| BuildingYear | 建築年 | 文字列型 | 1972年 | ※２ |
| Structure | 建物の構造 | 文字列型 | ＲＣ | ※２ |
| Use | 用途 | 文字列型 | 事務所 | ※２ |
| Purpose | 今後の利用目的 | 文字列型 | 事務所 | ※２ |
| Direction | 前面道路：方位 | 文字列型 | 北西 | ※２ |
| Classification | 前面道路：種類 | 文字列型 | 区道 | ※２ |
| Breadth | 前面道路：幅員（m） | 文字列型 | 8 | |
| CityPlanning | 都市計画 | 文字列型 | 商業地域 | ※２ |
| CoverageRatio | 建蔽率（%） | 文字列型 | 80 | |
| FloorAreaRatio | 容積率（%） | 文字列型 | 500 | |
| Period | 取引時点 | 文字列型 | 2015年第2四半期 | ※２ |
| Renovation | 改装 | 文字列型 | | ※２ |
| Remarks | 取引の事情等 | 文字列型 | | ※２ |
| PriceCategory | 価格情報区分 | 文字列型 | 不動産取引価格情報 | ※２ |
| DistrictCode | 地区コード | 文字列型 | 131020170 | データ更新のタイミングで変更することがあります。そのため、過去にAPIにて取得したデータの地区コード及び地区名との継続性に関し保証するものではありません。 |


# 用語

| 用語 | 意味 | このプロジェクトでの例 |
|---|---|---|
| 認証（Authentication） | 「あなたは誰？」の確認 | `POST /auth/login` でメール＋パスワードを検証 |
| 認可（Authorization） | 「あなたはこの操作をしていい？」の確認 | Bearer トークンを検証して `/chat` などへのアクセスを許可 |

日常会話では混同されがちだが、設計の文脈では区別する。

# ユーザー登録

## ユーザー管理テーブル

| カラム名      | データ型       | 内容                       |
| ------------- | -------------- | -------------------------- |
| id            | UUID           | ユーザーID（主キー）       |
| username      | 文字列         | ユーザー名                 |
| email         | 文字列         | メールアドレス             |
| password_hash | 文字列         | ハッシュ化されたパスワード |
| created_at    | タイムスタンプ | ユーザー登録日時           |
| updated_at    | タイムスタンプ | ユーザー情報更新日時       |

## 認証方式

- JWT（JSON Web Token）を使用
- パスワードはbcryptでハッシュ化（ソルトはbcrypt内部で管理）
- ログインはメールアドレスで識別
- JWTにはユーザーIDと有効期限を含める
- 保護されたエンドポイントではJWT検証を行う
- リフレッシュトークンは今後のスコープ

## JWT 概念

JWTはドット区切りの3パートからなる文字列。

```
eyJhbGc...  .  eyJ1c2Vy...  .  SflKxw...
───────────    ───────────    ───────────
 Header         Payload        Signature
(アルゴリズム)  (中身データ)   (改ざん検知)
```

**Payload の中身（例）**

```json
{
  "user_id": 42,
  "exp": 1713200000
}
```

Signature はサーバーの秘密鍵で署名される。秘密鍵を持たない第三者は Payload を改ざんできない。

## 認証フロー

```
クライアント                         サーバー
    │                                    │
    │  POST /auth/login                  │
    │  { email, password }               │
    │ ──────────────────────────────────>│
    │                                    │ bcryptでパスワード検証
    │                                    │ OKならJWTを生成
    │  { token: "eyJ..." }               │
    │ <──────────────────────────────────│
    │                                    │
    │  GET /chat/history                 │
    │  Authorization: Bearer eyJ...      │
    │ ──────────────────────────────────>│
    │                                    │ Signatureを検証
    │                                    │ expが切れていないか確認
    │                                    │ Payloadからuser_idを取り出す
    │  { history: [...] }                │
    │ <──────────────────────────────────│
```