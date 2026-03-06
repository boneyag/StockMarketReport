from database import SessionLocal, init_db
from models import DailySummary
from stock_api_controller import Massive

import datetime
from sqlalchemy import func
from sqlalchemy.dialects.postgresql import insert
import time


def get_last_date():
    session = SessionLocal()
    try:
        min_date = session.query(func.min(DailySummary.date)).scalar()
        if min_date is None:
            return datetime.datetime.now().date()
        return min_date
    finally:
        session.close()

def save_daily_summaries():
    init_db()
    session = SessionLocal()
    tickers = ['AAPL', 'META', 'MSFT', 'AMZN', 'GOOGL']

    last_record_date = get_last_date()
    date_list = [last_record_date - datetime.timedelta(day + 1) for day in range(120) if (last_record_date - datetime.timedelta(day + 1)).weekday()<5]
  
    massive = Massive()
    
    summaries = []
    for date in date_list:
        for ticker in tickers:
            daily_summary = massive.get_daily_ticker_summary(ticker=ticker, date=date.strftime('%Y-%m-%d'))
            if daily_summary:
                summaries.append(daily_summary)

        if len(summaries) > 0:
            try:
                for data in summaries:
                    stmt = insert(DailySummary).values(
                        date=data["from_"],
                        ticker=data["symbol"],
                        open=data["open"],
                        close=data["close"],
                        high=data["high"],
                        low=data["low"],
                        pre_market=data["pre_market"],
                        after_hours=data["after_hours"],
                        volume=data["volume"]
                    )
                    upsert_stmt = stmt.on_conflict_do_update(
                        index_elements=["date", "ticker"],
                        set_={
                            "open": stmt.excluded.open,
                            "close": stmt.excluded.close,
                            "high": stmt.excluded.high,
                            "low": stmt.excluded.low,
                            "pre_market": stmt.excluded.pre_market,
                            "after_hours": stmt.excluded.after_hours,
                            "volume": stmt.excluded.volume
                        }
                    )
                    session.execute(upsert_stmt)
                session.commit()
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")
            finally:
                session.close()

        print("Waiting 60s to refresh rate limit")
        time.sleep(60)
        
        summaries.clear()

save_daily_summaries()
