"""Classes do domínio: produto, item e carrinho."""

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional

from frete import EstrategiaFrete


@dataclass(frozen=True)
class Produto:
    nome: str
    preco: Decimal
    peso_kg: Decimal


@dataclass
class ItemCarrinho:
    produto: Produto
    quantidade: int

    def subtotal(self) -> Decimal:
        return self.produto.preco * self.quantidade

    def peso(self) -> Decimal:
        return self.produto.peso_kg * self.quantidade


class Carrinho:
    """Contexto do padrão Strategy: usa um frete sem saber qual é."""

    def __init__(self) -> None:
        self._itens: List[ItemCarrinho] = []
        self._frete: Optional[EstrategiaFrete] = None

    def adicionar_item(self, produto: Produto, quantidade: int = 1) -> None:
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        for item in self._itens:
            if item.produto == produto:
                item.quantidade += quantidade
                return

        self._itens.append(ItemCarrinho(produto, quantidade))

    def remover_item(self, produto: Produto) -> None:
        for item in self._itens:
            if item.produto == produto:
                self._itens.remove(item)
                return
        raise ValueError(f"{produto.nome} não está no carrinho.")

    def definir_frete(self, estrategia: EstrategiaFrete) -> None:
        """Permite trocar a forma de entrega em tempo de execução."""
        self._frete = estrategia

    def subtotal(self) -> Decimal:
        return sum((item.subtotal() for item in self._itens), Decimal("0.00"))

    def peso_total(self) -> Decimal:
        return sum((item.peso() for item in self._itens), Decimal("0"))

    def valor_frete(self) -> Decimal:
        if not self._itens:
            raise ValueError("O carrinho está vazio.")
        if self._frete is None:
            raise ValueError("Escolha uma forma de entrega.")
        # Delegação: o cálculo é responsabilidade da estratégia.
        return self._frete.calcular(self.subtotal(), self.peso_total())

    def total(self) -> Decimal:
        return self.subtotal() + self.valor_frete()
