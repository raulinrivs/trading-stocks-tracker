from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'


class MatchDetailSerializer(serializers.Serializer):
    buy_id = serializers.IntegerField()
    quantity = serializers.DecimalField(max_digits=20, decimal_places=8)
    buy_price = serializers.DecimalField(max_digits=20, decimal_places=8)
    proceeds = serializers.DecimalField(max_digits=20, decimal_places=8)
    cost = serializers.DecimalField(max_digits=20, decimal_places=8)
    pnl = serializers.DecimalField(max_digits=20, decimal_places=8)


class SalePLSerializer(serializers.Serializer):
    sell_id = serializers.IntegerField()
    symbol = serializers.CharField()
    sell_quantity = serializers.DecimalField(max_digits=20, decimal_places=8)
    sell_price = serializers.DecimalField(max_digits=20, decimal_places=8)
    total_proceeds = serializers.DecimalField(max_digits=20, decimal_places=8)
    total_cost = serializers.DecimalField(max_digits=20, decimal_places=8)
    total_pnl = serializers.DecimalField(max_digits=20, decimal_places=8)
    matches = MatchDetailSerializer(many=True)
