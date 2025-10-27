from django.utils.dateparse import parse_date
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, serializers
from datetime import datetime
import twstock
from . import utils
from .models import StockHistory


class StockHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = StockHistory
        exclude = ['id', 'stock_sid']


class RealtimeStockDataView(APIView):
    def get(self, request, stock_sid):
        if not utils.stock_sid_exists(stock_sid):
            return Response({'error': '錯誤的 stock sid。'}, status=status.HTTP_400_BAD_REQUEST)

        stock = twstock.realtime.get(stock_sid)

        if not stock['success']:
            return Response({'error': '暫時無法取得 stock data。'}, status=status.HTTP_502_BAD_GATEWAY)

        return Response({
            'time': {
                'query': datetime.today().strftime("%Y-%m-%d %H:%M:%S"),
                'content': stock['info']['time'],
            },
            'info': {
                'sid': stock['info']['code'],
                'name': stock['info']['name'],
                'fullname': stock['info']['fullname'],
            },
            'state': {
                'best_bid_price': stock['realtime']['best_bid_price'],
                'best_bid_volume': stock['realtime']['best_bid_volume'],
                'best_ask_price': stock['realtime']['best_ask_price'],
                'best_ask_volume': stock['realtime']['best_ask_volume'],
                'accumulate_trade_volume': stock['realtime']['accumulate_trade_volume'],
                'open': stock['realtime']['open'],
                'high': stock['realtime']['high'],
                'low': stock['realtime']['low'],
            }
        }, status=status.HTTP_200_OK)


class HistoryStockDataView(APIView):
    def get(self, request, stock_sid):
        if not utils.stock_sid_exists(stock_sid):
            return Response({'error': '錯誤的 stock sid。'}, status=status.HTTP_400_BAD_REQUEST)

        if not utils.has_stock_sid_history(stock_sid):
            return Response({'error': '缺少此 stock data。'}, status=status.HTTP_400_BAD_REQUEST)

        start_day = request.query_params.get('start_day', None)
        end_day = request.query_params.get('end_day', None)

        try:
            if start_day:
                start_date = parse_date(start_day)
            else:
                start_date = None

            if end_day:
                end_date = parse_date(end_day)
            else:
                end_date = None

            if start_date and end_date:
                if start_date > end_date:
                    return Response({'error': '開始日期不能晚於結束日期。'}, status=status.HTTP_400_BAD_REQUEST)
                else:
                    stock_history = StockHistory.objects.filter(stock_sid=stock_sid, date__range=(start_date, end_date))
            elif start_date:
                stock_history = StockHistory.objects.filter(stock_sid=stock_sid, date__gte=start_date)
            elif end_date:
                stock_history = StockHistory.objects.filter(stock_sid=stock_sid, date__lte=end_date)
            else:
                stock_history = StockHistory.objects.filter(stock_sid=stock_sid)

            serializer = StockHistorySerializer(stock_history, many=True)

            return Response(serializer.data, status=status.HTTP_200_OK)

        except ValueError:
            return Response({'error': '日期格式錯誤。請使用 YYYY-MM-DD 格式。'}, status=status.HTTP_400_BAD_REQUEST)
