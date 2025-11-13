from django.urls import path
from .views import TransactionListCreateView, sale_pl_detail

urlpatterns = [
    path('transactions/', TransactionListCreateView.as_view(), name='transactions'),
    path('sales/<int:pk>/pl/', sale_pl_detail, name='sale-pl'),
]
