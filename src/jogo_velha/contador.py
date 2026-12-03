"""Contador de nós expandidos, usado para comparar os algoritmos de busca."""


class ContadorNos:
    """Conta quantos estados a busca visitou."""

    def __init__(self) -> None:
        self._nos_expandidos = 0

    @property
    def nos_expandidos(self) -> int:
        return self._nos_expandidos

    def incrementar(self) -> None:
        """Registra a visita a mais um estado."""
        self._nos_expandidos += 1

    def zerar(self) -> None:
        """Volta a contagem para zero (antes de uma nova medição)."""
        self._nos_expandidos = 0
