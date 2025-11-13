from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    balance = models.DecimalField(
        max_digits=15, 
        decimal_places=2, 
        default=0,
        help_text="Saldo disponível do usuário em R$"
    )
    cei_cpf = models.CharField(
        max_length=14,
        blank=True,
        null=True,
        help_text="CPF para acesso ao CEI (Canal Eletrônico do Investidor)"
    )
    cei_password = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Senha criptografada para acesso ao CEI"
    )
    
    def __str__(self):
        return self.username
