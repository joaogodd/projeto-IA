class ContadorNos:
    def __init__(self) -> None:
        self._nos_expandidos = 0

    @property
    def nos_expandidos(self) -> int:
        return self._nos_expandidos

    def incrementar(self) -> None:
        self._nos_expandidos += 1

    def zerar(self) -> None:
        self._nos_expandidos = 0
