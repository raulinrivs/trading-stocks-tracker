from django.test import TestCase
from decimal import Decimal
from trades.models import Transaction
from trades import matching


class MatchingTests(TestCase):
    def setUp(self):
        Transaction.objects.create(symbol='TST', type='BUY', quantity=Decimal('100'), price=Decimal('10'))
        Transaction.objects.create(symbol='TST', type='BUY', quantity=Decimal('50'), price=Decimal('12'))

    def test_fifo_match(self):
        sell = Transaction.objects.create(symbol='TST', type='SELL', quantity=Decimal('120'), price=Decimal('15'))
        matches, total_cost, proceeds = matching.match_fifo(sell)
        self.assertEqual(len(matches), 2)
        # first 100 at 10, next 20 at 12
        self.assertEqual(total_cost, Decimal('100') * Decimal('10') + Decimal('20') * Decimal('12'))
        self.assertEqual(proceeds, Decimal('120') * Decimal('15'))

    def test_avg_cost_match(self):
        sell = Transaction.objects.create(symbol='TST', type='SELL', quantity=Decimal('50'), price=Decimal('15'))
        matches, total_cost, proceeds = matching.match_avg_cost(sell)
        # average cost = (100*10 + 50*12) / 150 = (1000+600)/150 = 1600/150 = 10.666...
        avg_cost = total_cost / sell.quantity
        self.assertTrue(avg_cost > Decimal('10'))
        self.assertEqual(proceeds, sell.quantity * sell.price)
