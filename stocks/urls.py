from django.urls import path
from . import views

urlpatterns = [
    path('realtime/<str:stock_sid>/', views.RealtimeStockDataView.as_view(), name='get_realtime_stock_data'),
    path('history/<str:stock_sid>/', views.HistoryStockDataView.as_view(), name='get_history_stock_data'),
]



