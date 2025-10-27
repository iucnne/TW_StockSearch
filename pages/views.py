from django.shortcuts import render
from django.conf import settings


def home(request):
    return render(request, 'home.html')


def realtime(request):
    context = {
        'available_stocks': settings.ALL_STOCKS_INFO.values(),
        'stock_meta_keys': {
            'time': {
                'query': '當前查詢時間',
                'content': '資料最新時間',
            },
            'info': {
                'sid': '股票代號',
                'name': '股票名稱',
                'fullname': '股票全名',
            },
            'state': {
                'best_bid_price': '最佳買入價',
                'best_bid_volume': '最佳買入數量',
                'best_ask_price': '最佳賣出價',
                'best_ask_volume': '最佳賣出數量',
                'high': '最高價',
                'low': '最低價',
                'open': '開盤價',
                'accumulate_trade_volume': '累計成交量',
            }
        }
    }
    return render(request, 'realtime.html', context)


def history(request):
    context = {
        'available_stocks': [settings.ALL_STOCKS_INFO[sid] for sid in settings.HISTORY_STOCK_SIDS],
    }
    return render(request, 'history.html', context)
