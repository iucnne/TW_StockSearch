from django.db import models


class StockHistory(models.Model):
    stock_sid = models.CharField(max_length=10)
    date = models.DateField()
    volume = models.BigIntegerField()       # 總成交股數
    amount = models.BigIntegerField()       # 總成交金額
    open = models.FloatField()              # 開盤價
    high = models.FloatField()              # 盤中最高價
    low = models.FloatField()               # 盤中最低價
    close = models.FloatField()             # 收盤價
    change = models.FloatField()            # 漲跌價差
    transaction = models.IntegerField()     # 成交筆數

    class Meta:
        unique_together = ('stock_sid', 'date')
