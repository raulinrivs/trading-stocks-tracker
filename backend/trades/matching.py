from decimal import Decimal
from typing import List, Dict, Tuple
from .models import Transaction


class MatchError(Exception):
    pass


def get_open_buys(symbol: str) -> List[Transaction]:
    return list(Transaction.objects.filter(symbol=symbol, type='BUY').order_by('trade_date', 'id'))


def match_fifo(sell: Transaction) -> Tuple[List[Dict], Decimal, Decimal]:
    """Match a sell using FIFO against open buys.

    Returns (matches, total_cost, total_proceeds)
    Each match: {'buy': Transaction, 'quantity': Decimal}
    """
    qty_to_match = sell.quantity
    matches = []
    total_cost = Decimal('0')
    total_proceeds = Decimal('0')

    buys = get_open_buys(sell.symbol)

    for b in buys:
        if qty_to_match <= 0:
            break
        available = b.quantity
        take = min(available, qty_to_match)
        matches.append({'buy': b, 'quantity': take})
        total_cost += take * b.price
        total_proceeds += take * sell.price
        qty_to_match -= take

    if qty_to_match > 0:
        raise MatchError('Not enough buys to match this sell')

    return matches, total_cost, total_proceeds


def match_lifo(sell: Transaction):
    buys = list(Transaction.objects.filter(symbol=sell.symbol, type='BUY').order_by('-trade_date', '-id'))
    # adapt FIFO logic by reversing order
    qty_to_match = sell.quantity
    matches = []
    total_cost = Decimal('0')
    total_proceeds = Decimal('0')

    for b in buys:
        if qty_to_match <= 0:
            break
        available = b.quantity
        take = min(available, qty_to_match)
        matches.append({'buy': b, 'quantity': take})
        total_cost += take * b.price
        total_proceeds += take * sell.price
        qty_to_match -= take

    if qty_to_match > 0:
        raise MatchError('Not enough buys to match this sell')

    return matches, total_cost, total_proceeds


def match_avg_cost(sell: Transaction):
    buys = list(Transaction.objects.filter(symbol=sell.symbol, type='BUY'))
    total_qty = sum((b.quantity for b in buys), Decimal('0'))
    if total_qty < sell.quantity:
        raise MatchError('Not enough quantity to match')
    total_cost = sum((b.quantity * b.price for b in buys), Decimal('0'))
    avg_cost = total_cost / total_qty
    matches = [{'buy': None, 'quantity': sell.quantity, 'avg_cost': avg_cost}]
    proceeds = sell.quantity * sell.price
    cost = sell.quantity * avg_cost
    return matches, cost, proceeds
