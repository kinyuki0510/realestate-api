from datetime import datetime, timezone

from sqlalchemy import BigInteger, DateTime, Identity, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, Identity(), primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )


class TradeRaw(Base):
    __tablename__ = "trades_raw"

    id: Mapped[int] = mapped_column(Integer, Identity(), primary_key=True)
    type: Mapped[str | None] = mapped_column(String, nullable=True)
    region: Mapped[str | None] = mapped_column(String, nullable=True)
    municipality_code: Mapped[str | None] = mapped_column(String, nullable=True)
    prefecture: Mapped[str | None] = mapped_column(String, nullable=True)
    municipality: Mapped[str | None] = mapped_column(String, nullable=True)
    district_name: Mapped[str | None] = mapped_column(String, nullable=True)
    trade_price: Mapped[str | None] = mapped_column(String, nullable=True)
    price_per_unit: Mapped[str | None] = mapped_column(String, nullable=True)
    nearest_station: Mapped[str | None] = mapped_column(String, nullable=True)
    nearest_station_distance: Mapped[str | None] = mapped_column(String, nullable=True)
    floor_plan: Mapped[str | None] = mapped_column(String, nullable=True)
    area: Mapped[str | None] = mapped_column(String, nullable=True)
    unit_price: Mapped[str | None] = mapped_column(String, nullable=True)
    land_shape: Mapped[str | None] = mapped_column(String, nullable=True)
    frontage: Mapped[str | None] = mapped_column(String, nullable=True)
    total_floor_area: Mapped[str | None] = mapped_column(String, nullable=True)
    building_year: Mapped[str | None] = mapped_column(String, nullable=True)
    structure: Mapped[str | None] = mapped_column(String, nullable=True)
    use: Mapped[str | None] = mapped_column(String, nullable=True)
    purpose: Mapped[str | None] = mapped_column(String, nullable=True)
    direction: Mapped[str | None] = mapped_column(String, nullable=True)
    classification: Mapped[str | None] = mapped_column(String, nullable=True)
    breadth: Mapped[str | None] = mapped_column(String, nullable=True)
    city_planning: Mapped[str | None] = mapped_column(String, nullable=True)
    coverage_ratio: Mapped[str | None] = mapped_column(String, nullable=True)
    floor_area_ratio: Mapped[str | None] = mapped_column(String, nullable=True)
    period: Mapped[str | None] = mapped_column(String, nullable=True)
    renovation: Mapped[str | None] = mapped_column(String, nullable=True)
    remarks: Mapped[str | None] = mapped_column(String, nullable=True)
    price_category: Mapped[str | None] = mapped_column(String, nullable=True)
    district_code: Mapped[str | None] = mapped_column(String, nullable=True)


class Trade(Base):
    __tablename__ = "trades"

    id: Mapped[int] = mapped_column(Integer, Identity(), primary_key=True)
    type: Mapped[str | None] = mapped_column(String, nullable=True)
    region: Mapped[str | None] = mapped_column(String, nullable=True)
    municipality_code: Mapped[str | None] = mapped_column(String, nullable=True)
    prefecture: Mapped[str | None] = mapped_column(String, nullable=True)
    municipality: Mapped[str | None] = mapped_column(String, nullable=True)
    district_name: Mapped[str | None] = mapped_column(String, nullable=True)
    trade_price: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    price_per_unit: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    nearest_station: Mapped[str | None] = mapped_column(String, nullable=True)
    nearest_station_distance: Mapped[str | None] = mapped_column(String, nullable=True)
    floor_plan: Mapped[str | None] = mapped_column(String, nullable=True)
    area: Mapped[int | None] = mapped_column(Integer, nullable=True)
    unit_price: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    land_shape: Mapped[str | None] = mapped_column(String, nullable=True)
    frontage: Mapped[str | None] = mapped_column(String, nullable=True)
    total_floor_area: Mapped[int | None] = mapped_column(Integer, nullable=True)
    building_year: Mapped[str | None] = mapped_column(String, nullable=True)
    structure: Mapped[str | None] = mapped_column(String, nullable=True)
    use: Mapped[str | None] = mapped_column(String, nullable=True)
    purpose: Mapped[str | None] = mapped_column(String, nullable=True)
    direction: Mapped[str | None] = mapped_column(String, nullable=True)
    classification: Mapped[str | None] = mapped_column(String, nullable=True)
    breadth: Mapped[str | None] = mapped_column(String, nullable=True)
    city_planning: Mapped[str | None] = mapped_column(String, nullable=True)
    coverage_ratio: Mapped[int | None] = mapped_column(Integer, nullable=True)
    floor_area_ratio: Mapped[int | None] = mapped_column(Integer, nullable=True)
    period: Mapped[str | None] = mapped_column(String, nullable=True)
    renovation: Mapped[str | None] = mapped_column(String, nullable=True)
    remarks: Mapped[str | None] = mapped_column(String, nullable=True)
    price_category: Mapped[str | None] = mapped_column(String, nullable=True)
    district_code: Mapped[str | None] = mapped_column(String, nullable=True)
