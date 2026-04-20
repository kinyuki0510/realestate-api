#!/bin/bash

temp_dir=".temp_dir"
mkdir -p $temp_dir

# スクリプト終了時に確実にフォルダを削除
# $TEMP_DIR未設定の場合に備えて、rmコマンドの前に$TEMP_DIRを確認する
trap 'if [ -n "$temp_dir" ] && [ -d "$temp_dir" ]; then rm -rf "$temp_dir"; fi' EXIT

json_file=$(mktemp -p "$temp_dir" --suffix=.json)
zip_file=$(mktemp -p "$temp_dir" --suffix=.zip)

curl -H "ocp-apim-subscription-key: 6da659233e9c4d3b9daaedfb22c750d9" \
    "https://www.reinfolib.mlit.go.jp/in-api/api-aur/aur/csv/transactionPrices?language=ja&areaCondition=address&prefecture=12&transactionPrice=true&closedPrice=true&kind=residential&seasonFrom=20252&seasonTo=20253" \
    -o "$json_file"
#curl -H "ocp-apim-subscription-key: 6da659233e9c4d3b9daaedfb22c750d9" \
#    "https://www.reinfolib.mlit.go.jp/in-api/api-aur/aur/csv/transactionPrices?language=ja&areaCondition=address&prefecture=12&transactionPrice=true&closedPrice=true&kind=residential&seasonFrom=20053&seasonTo=20253" \
#    -o "$json_file"

# base64エンコードされたZIPを取り出してデコード
jq -r '.body' "$json_file" | base64 -d > "$zip_file"

# 解凍してCSVを取り出す
unzip -o "$zip_file" -d "$temp_dir"

# 解凍後のCSVをUTF-8に変換
csv_file=$(ls "$temp_dir"/*.csv | head -1)
csv_utf8="${csv_file}_utf8.csv"
iconv -f CP932 -t UTF-8 "$csv_file" | tr -d '\r' > "$csv_utf8"

# DBに取り込む（TRUNCATE → COPYを同一トランザクションで実行）
# CSVの列順: 種類,価格情報区分,地域,市区町村コード,都道府県名,市区町村名,地区名,
#             最寄駅：名称,最寄駅：距離（分）,取引価格（総額）,坪単価,面積（㎡）,
#             取引価格（㎡単価）,土地の形状,間口,延床面積（㎡）,建築年,建物の構造,
#             用途,今後の利用目的,前面道路：方位,前面道路：種類,前面道路：幅員（ｍ）,
#             都市計画,建ぺい率（％）,容積率（％）,取引時期,取引の事情等
# https://www.reinfolib.mlit.go.jp/help/apiManual/xit001/
(
  echo "BEGIN;"
  echo "TRUNCATE trades_raw;"
  echo "COPY trades_raw (
    type,
    price_category,
    region,
    municipality_code,
    prefecture,
    municipality,
    district_name,
    nearest_station,
    nearest_station_distance,
    trade_price,
    price_per_unit,
    area,
    unit_price,
    land_shape,
    frontage,
    total_floor_area,
    building_year,
    structure,
    use,
    purpose,
    direction,
    classification,
    breadth,
    city_planning,
    coverage_ratio,
    floor_area_ratio,
    period,
    remarks
) FROM STDIN WITH (FORMAT csv, HEADER true);"
  cat "$csv_utf8"
  echo "\."
  echo "TRUNCATE trades;"
  echo "INSERT INTO trades (
    type,
    price_category,
    region,
    municipality_code,
    prefecture,
    municipality,
    district_name,
    nearest_station,
    nearest_station_distance,
    trade_price,
    price_per_unit,
    area,
    unit_price,
    land_shape,
    frontage,
    total_floor_area,
    building_year,
    structure,
    use,
    purpose,
    direction,
    classification,
    breadth,
    city_planning,
    coverage_ratio,
    floor_area_ratio,
    period,
    remarks
) SELECT
    type,
    price_category,
    region,
    municipality_code,
    prefecture,
    municipality,
    district_name,
    nearest_station,
    nearest_station_distance,
    extract_bigint(trade_price),
    extract_bigint(price_per_unit),
    extract_int(area),
    extract_bigint(unit_price),
    land_shape,
    frontage,
    extract_int(total_floor_area),
    building_year,
    structure,
    use,
    purpose,
    direction,
    classification,
    breadth,
    city_planning,
    extract_int(coverage_ratio),
    extract_int(floor_area_ratio),
    period,
    remarks
FROM trades_raw;"
  echo "COMMIT;"
) | docker compose exec -T db psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}"