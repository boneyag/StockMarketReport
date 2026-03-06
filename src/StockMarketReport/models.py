from sqlalchemy import MetaData, Table, Column, Date, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

import datetime

class Base(DeclarativeBase):
    pass

class DailySummary(Base):
    __tablename__ = 'daily_summary'

    date: Mapped[datetime.date] = mapped_column(Date, primary_key=True)
    ticker: Mapped[str] = mapped_column(String(10), primary_key=True)
    open: Mapped[float] = mapped_column(Numeric(6, 2))
    open: Mapped[float] = mapped_column(Numeric(6, 2))
    close: Mapped[float] = mapped_column(Numeric(6, 2))
    high: Mapped[float] = mapped_column(Numeric(6, 2))
    low: Mapped[float] = mapped_column(Numeric(6, 2))
    pre_market: Mapped[float] = mapped_column(Numeric(6, 2))
    after_hours: Mapped[float] = mapped_column(Numeric(6, 2))
    volume: Mapped[float] = mapped_column(Numeric(16, 6))
