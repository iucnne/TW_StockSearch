from django.apps import AppConfig
from django.conf import settings
import threading


class StocksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'stocks'

    def ready(self):
        if settings.HISTORY_STOCK_SIDS:
            from . import utils

            def fetch_data():
                for stock_sid in settings.HISTORY_STOCK_SIDS:
                    utils.fetch_stock_sid_history(stock_sid)

            threading.Thread(target=fetch_data).start()
