Creating Stock data agent with OpenAI models/agents and Massive.com REST API

FAANG tickers
META
AMZN
AAPL
NFLX
GOOGL

Uses Massive's daily OLHC ticker summary of M(F)AANG. 
    - Using the basic API key. Rate is 5 requests per minute. Therefore, the process sleeps every minute before fetching data for another day (note: we make 5 requests for each FAANG company which reach the limit free tiar)
Using Postgres with SQLAlchemy to store/retrieve data.