"""Demonstração no console. Execute com:  python main.py"""

from decimal import Decimal

from carrinho import Carrinho, Produto
from frete import FretePAC, FreteSedex, RetiradaNaLoja


def reais(valor: Decimal) -> str:
    return f"R$ {valor:.2f}".replace(".", ",")


def main() -> None:
    teclado = Produto("Teclado mecânico", Decimal("250.00"), Decimal("1.2"))
    mouse = Produto("Mouse sem fio", Decimal("90.00"), Decimal("0.2"))

    carrinho = Carrinho()
    carrinho.adicionar_item(teclado)
    carrinho.adicionar_item(mouse, 2)

    print(f"Subtotal: {reais(carrinho.subtotal())}")
    print(f"Peso total: {carrinho.peso_total()} kg\n")

    # O mesmo carrinho, com estratégias diferentes.
    for estrategia in (FretePAC(), FreteSedex(), RetiradaNaLoja()):
        carrinho.definir_frete(estrategia)
        print(
            f"{estrategia.nome:<18} frete {reais(carrinho.valor_frete()):>9}"
            f"   total {reais(carrinho.total())}"
        )


if __name__ == "__main__":
    main()
