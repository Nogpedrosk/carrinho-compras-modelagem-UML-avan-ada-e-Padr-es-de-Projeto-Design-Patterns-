"""Testes automatizados. Execute com:  python -m unittest -v"""

import unittest
from decimal import Decimal

from carrinho import Carrinho, Produto
from frete import EstrategiaFrete, FretePAC, FreteSedex, RetiradaNaLoja


class TestCarrinho(unittest.TestCase):
    def setUp(self):
        self.livro = Produto("Livro", Decimal("50.00"), Decimal("0.5"))
        self.carrinho = Carrinho()
        self.carrinho.adicionar_item(self.livro, 2)

    def test_subtotal_e_peso(self):
        self.assertEqual(self.carrinho.subtotal(), Decimal("100.00"))
        self.assertEqual(self.carrinho.peso_total(), Decimal("1.0"))

    def test_cada_estrategia(self):
        casos = [(FretePAC(), "14.50"), (FreteSedex(), "26.00"), (RetiradaNaLoja(), "0")]
        for estrategia, esperado in casos:
            self.carrinho.definir_frete(estrategia)
            self.assertEqual(self.carrinho.valor_frete(), Decimal(esperado))

    def test_nova_estrategia_sem_alterar_o_carrinho(self):
        class FreteMotoboy(EstrategiaFrete):
            nome = "Motoboy"

            def calcular(self, subtotal, peso_kg):
                return Decimal("8.00")

        self.carrinho.definir_frete(FreteMotoboy())
        self.assertEqual(self.carrinho.total(), Decimal("108.00"))

    def test_sem_frete_escolhido(self):
        with self.assertRaises(ValueError):
            self.carrinho.total()

    def test_carrinho_vazio(self):
        self.carrinho.remover_item(self.livro)
        self.carrinho.definir_frete(FretePAC())
        with self.assertRaises(ValueError):
            self.carrinho.total()

    def test_quantidade_invalida(self):
        with self.assertRaises(ValueError):
            self.carrinho.adicionar_item(self.livro, 0)


if __name__ == "__main__":
    unittest.main()
