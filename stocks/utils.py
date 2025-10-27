from django.conf import settings
from datetime import datetime
import twstock
from .models import StockHistory


def stock_sid_exists(stock_sid):
    return stock_sid in settings.ALL_STOCKS_INFO


def has_stock_sid_history(stock_sid):
    return stock_sid in settings.HISTORY_STOCK_SIDS


def fetch_stock_sid_history(stock_sid):
    stock = twstock.Stock(stock_sid)
    latest_record = StockHistory.objects.filter(stock_sid=stock_sid).order_by('date').last()
    start_date = latest_record.date if latest_record else datetime(2020, 1, 1)

    print(f'Fetching data for {stock_sid} from {start_date} to {datetime.today().date()}')

    for record in stock.fetch_from(start_date.year, start_date.month):
        StockHistory.objects.update_or_create(
            stock_sid=stock_sid,
            date=record.date,
            defaults={
                'volume': record.capacity,
                'amount': record.turnover,
                'open': record.open,
                'high': record.high,
                'low': record.low,
                'close': record.close,
                'change': record.change,
                'transaction': record.transaction,
            }
        )
