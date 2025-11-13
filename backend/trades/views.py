from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from decimal import Decimal
from django.db import transaction
from .models import Transaction
from .serializers import TransactionSerializer, SalePLSerializer
from . import matching


class TransactionListCreateView(generics.ListCreateAPIView):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        user = self.request.user
        trans_type = serializer.validated_data['type']
        quantity = serializer.validated_data['quantity']
        price = serializer.validated_data.get('price', 0)
        
        # Atualizar saldo do usuário
        with transaction.atomic():
            if trans_type == 'BUY':
                # Compra diminui o saldo
                total_cost = quantity * price
                if user.balance < total_cost:
                    from rest_framework.exceptions import ValidationError
                    raise ValidationError({'detail': f'Saldo insuficiente. Disponível: R$ {user.balance}'})
                user.balance -= total_cost
                user.save()
            elif trans_type == 'SELL':
                # Venda aumenta o saldo
                total_proceeds = quantity * price
                user.balance += total_proceeds
                user.save()
            elif trans_type == 'DIVIDEND':
                # Dividendo aumenta o saldo
                user.balance += price
                user.save()
            
            serializer.save(user=user)


@api_view(['GET'])
def sale_pl_detail(request, pk):
    try:
        sell = Transaction.objects.get(pk=pk, type='SELL', user=request.user)
    except Transaction.DoesNotExist:
        return Response({'detail': 'Sell not found'}, status=status.HTTP_404_NOT_FOUND)

    method = request.query_params.get('method', 'FIFO').upper()
    try:
        if method == 'FIFO':
            matches, total_cost, total_proceeds = matching.match_fifo(sell)
            match_items = []
            for m in matches:
                b = m['buy']
                q = m['quantity']
                cost = q * b.price
                proceeds = q * sell.price
                pnl = proceeds - cost
                match_items.append({
                    'buy_id': b.id,
                    'quantity': q,
                    'buy_price': b.price,
                    'proceeds': proceeds,
                    'cost': cost,
                    'pnl': pnl,
                })
        elif method == 'LIFO':
            matches, total_cost, total_proceeds = matching.match_lifo(sell)
            match_items = []
            for m in matches:
                b = m['buy']
                q = m['quantity']
                cost = q * b.price
                proceeds = q * sell.price
                pnl = proceeds - cost
                match_items.append({
                    'buy_id': b.id,
                    'quantity': q,
                    'buy_price': b.price,
                    'proceeds': proceeds,
                    'cost': cost,
                    'pnl': pnl,
                })
        elif method == 'AVG' or method == 'CUSTO_MEDIO':
            matches, total_cost, total_proceeds = matching.match_avg_cost(sell)
            m = matches[0]
            match_items = [{
                'buy_id': None,
                'quantity': m['quantity'],
                'buy_price': m['avg_cost'],
                'proceeds': total_proceeds,
                'cost': total_cost,
                'pnl': total_proceeds - total_cost,
            }]
        else:
            return Response({'detail': 'Invalid method'}, status=status.HTTP_400_BAD_REQUEST)

    except matching.MatchError as e:
        return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    serializer = SalePLSerializer({
        'sell_id': sell.id,
        'symbol': sell.symbol,
        'sell_quantity': sell.quantity,
        'sell_price': sell.price,
        'total_proceeds': total_proceeds,
        'total_cost': total_cost,
        'total_pnl': total_proceeds - total_cost,
        'matches': match_items,
    })

    return Response(serializer.data)
