from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ConfiguracaoTriagem:
    """Parâmetros do domínio — espelham opções típicas de um bot de afiliados."""

    marketplaces_habilitados: set[str] = field(
        default_factory=lambda: {"mercadolivre", "amazon", "shopee"}
    )
    frases_bloqueadas: tuple[str, ...] = ()
    limiar_prioridade_desconto: int = 30