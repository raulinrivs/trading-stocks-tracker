from django.db import models
from django.utils import timezone
from django.conf import settings


class Transaction(models.Model):
    TYPE_CHOICES = (
        ('BUY', 'Buy'),
        ('SELL', 'Sell'),
        ('DIVIDEND', 'Dividend'),
    )

    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transactions',
        null=True,  # Permitir null temporariamente para migration
        blank=True
    )
    symbol = models.CharField(max_length=32)
    type = models.CharField(max_length=16, choices=TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    trade_date = models.DateTimeField(default=timezone.now)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['trade_date', 'id']

    def __str__(self):
        return f"{self.symbol} {self.type} {self.quantity} @ {self.price}"
