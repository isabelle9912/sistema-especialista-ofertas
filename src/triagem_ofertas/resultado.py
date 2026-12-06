from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class AcaoTriagem(str, Enum):
    ENCAMINHAR = "encaminhar"
    IGNORAR = "ignorar"
    PRIORIDADE_ALTA = "prioridade_alta"


@dataclass(frozen=True)
class ResultadoTriagem:
    acao: AcaoTriagem
    motivos: tuple[str, ...] = ()
    fatos: dict[str, Any] = field(default_factory=dict)
    regras_disparadas: tuple[str, ...] = ()