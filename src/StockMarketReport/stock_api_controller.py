
from massive import RESTClient
from massive.exceptions import BadResponse

import os

class Massive:
    def __init__(self):
        self.client = RESTClient(os.getenv('MASSIVE_KEY'), trace=True, verbose=True)

    def get_daily_ticker_summary(self, ticker, date):
        try:
            response = self.client.get_daily_open_close_agg(ticker=ticker, date=date, adjusted=True)
            return response.__dict__  #  To serialize Massive native objects
        except BadResponse as e:
            print(f"Skipping {ticker} on {date}: {e}")
            return None
        