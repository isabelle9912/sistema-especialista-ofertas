from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Fato:
    """Afirmação sobre o mundo com identificador, valor e origem."""

    nome: str
    valor: Any
    origem: str = "entrada"

    def chave(self) -> str:
        return self.nome