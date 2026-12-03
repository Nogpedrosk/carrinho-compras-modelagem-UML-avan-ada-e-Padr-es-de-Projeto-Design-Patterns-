"""Estratégias de cálculo de frete (padrão Strategy)."""

from abc import ABC, abstractmethod
from decimal import Decimal


class EstrategiaFrete(ABC):
    """Contrato que toda forma de entrega precisa cumprir."""

    nome: str

    @abstractmethod
    def calcular(self, subtotal: Decimal, peso_kg: Decimal) -> Decimal:
        """Devolve o valor do frete."""


class FretePAC(EstrategiaFrete):
    nome = "PAC"

    def calcular(self, subtotal: Decimal, peso_kg: Decimal) -> Decimal:
        # Entrega econômica: taxa base menor e quilo mais barato.
        return Decimal("12.00") + Decimal("2.50") * peso_kg


class FreteSedex(EstrategiaFrete):
    nome = "Sedex"

    def calcular(self, subtotal: Decimal, peso_kg: Decimal) -> Decimal:
        # Entrega rápida, por isso mais cara.
        return Decimal("22.00") + Decimal("4.00") * peso_kg


class RetiradaNaLoja(EstrategiaFrete):
    nome = "Retirada na loja"

    def calcular(self, subtotal: Decimal, peso_kg: Decimal) -> Decimal:
        return Decimal("0.00")
