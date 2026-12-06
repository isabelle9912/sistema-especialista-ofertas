from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Callable

if TYPE_CHECKING:
    from triagem_ofertas.base_conhecimento import BaseConhecimento


OperadorComparacao = Callable[[Any, Any], bool]


def _igual(esperado: Any, obtido: Any) -> bool:
    return obtido == esperado


def _maior_ou_igual(esperado: Any, obtido: Any) -> bool:
    if obtido is None:
        return False
    return obtido >= esperado


OPERADORES: dict[str, OperadorComparacao] = {
    "==": _igual,
    ">=": _maior_ou_igual,
}


@dataclass(frozen=True)
class Condicao:
    """Antecedente de uma regra: nome do fato, valor esperado e operador."""

    fato: str
    valor: Any
    operador: str = "=="

    def satisfeita_por(self, base: BaseConhecimento) -> bool:
        comparar = OPERADORES.get(self.operador)
        if comparar is None:
            raise ValueError(f"Operador desconhecido: {self.operador}")
        return comparar(self.valor, base.obter(self.fato))


@dataclass(frozen=True)
class Regra:
    """Regra de produção SE <condições> ENTÃO <conclusões>."""

    identificador: str
    descricao: str
    condicoes: tuple[Condicao, ...]
    conclusoes: tuple[tuple[str, Any], ...]
    prioridade: int = 0

    def aplicavel(self, base: BaseConhecimento) -> bool:
        return all(condicao.satisfeita_por(base) for condicao in self.condicoes)

    def aplicar(self, base: BaseConhecimento) -> list[str]:
        fatos_derivados: list[str] = []
        for nome, valor in self.conclusoes:
            base.adicionar_fato(nome, valor, origem=f"regra:{self.identificador}")
            fatos_derivados.append(nome)
        base.registrar_regra_disparada(self.identificador)
        return fatos_derivados