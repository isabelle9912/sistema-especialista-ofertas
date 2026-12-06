from __future__ import annotations

from typing import Any

from triagem_ofertas.fato import Fato
from triagem_ofertas.regra import Regra


class BaseConhecimento:
    """Memória de trabalho: fatos conhecidos e regras cadastradas."""

    def __init__(self) -> None:
        self._fatos: dict[str, Fato] = {}
        self._regras: list[Regra] = []
        self._regras_disparadas: list[str] = []

    def limpar(self) -> None:
        self._fatos.clear()
        self._regras_disparadas.clear()

    def adicionar_fato(self, nome: str, valor: Any, origem: str = "entrada") -> None:
        self._fatos[nome] = Fato(nome=nome, valor=valor, origem=origem)

    def obter(self, nome: str, padrao: Any = None) -> Any:
        fato = self._fatos.get(nome)
        return padrao if fato is None else fato.valor

    def possui(self, nome: str) -> bool:
        return nome in self._fatos

    def fatos_como_dict(self) -> dict[str, Any]:
        return {nome: fato.valor for nome, fato in self._fatos.items()}

    def listar_fatos(self) -> list[Fato]:
        return list(self._fatos.values())

    def cadastrar_regra(self, regra: Regra) -> None:
        self._regras.append(regra)
        self._regras.sort(key=lambda r: r.prioridade, reverse=True)

    def cadastrar_regras(self, regras: list[Regra]) -> None:
        for regra in regras:
            self.cadastrar_regra(regra)

    def regras(self) -> list[Regra]:
        return list(self._regras)

    def registrar_regra_disparada(self, identificador: str) -> None:
        self._regras_disparadas.append(identificador)

    def regras_disparadas(self) -> list[str]:
        return list(self._regras_disparadas)