from __future__ import annotations

import re
import unicodedata

from triagem_ofertas.base_conhecimento import BaseConhecimento
from triagem_ofertas.configuracao import ConfiguracaoTriagem

_PATTERNS = {
    "shopee": re.compile(
        r"(?:https?://)?(?:www\.)?(?:shopee\.com\.br|s\.shopee\.com\.br|shope\.ee)/[^\s<>]+",
        re.IGNORECASE,
    ),
    "mercadolivre": re.compile(
        r"https?://[^\s]*mercadolivre\.com(?:\.br)?/[^\s]+|https?://(?:www\.)?meli\.la/[^\s]+",
        re.IGNORECASE,
    ),
    "amazon": re.compile(
        r"(?:https?://)?(?:www\.)?(?:amazon\.com\.br|amzn\.to|amzlink\.to|amaznlink\.com\.br|link\.amazon)/[^\s<>]+",
        re.IGNORECASE,
    ),
    "aliexpress": re.compile(
        r"(?:https?://)?(?:www\.)?(?:aliexpress\.com|a\.aliexpress\.com)/[^\s]+",
        re.IGNORECASE,
    ),
    "magazineluiza": re.compile(
        r"(?:magazineluiza\.com\.br|magazineluiza\.onelink\.me)",
        re.IGNORECASE,
    ),
}

_CAMPANHA_ALIEXPRESS = ("Rescue Coins daily on Aliexpress", "Show more")
_DESCONTO = re.compile(r"(\d{1,3})\s*%", re.IGNORECASE)


class ExtratorFatos:
    """Transforma texto bruto da mensagem em fatos observáveis para o motor."""

    def __init__(self, configuracao: ConfiguracaoTriagem | None = None) -> None:
        self._config = configuracao or ConfiguracaoTriagem()

    def extrair(self, texto_bruto: str, base: BaseConhecimento | None = None) -> BaseConhecimento:
        base = base or BaseConhecimento()
        texto = unicodedata.normalize("NFKD", texto_bruto or "")

        base.adicionar_fato("texto_original", texto_bruto, origem="entrada")

        campanha_ali = any(s in texto for s in _CAMPANHA_ALIEXPRESS)
        base.adicionar_fato("campanha_moedas_aliexpress", campanha_ali)

        tem_magalu = bool(_PATTERNS["magazineluiza"].search(texto))
        base.adicionar_fato("contem_loja_bloqueada_magalu", tem_magalu)

        marketplaces_detectados: list[str] = []
        for nome, pattern in _PATTERNS.items():
            if nome == "magazineluiza":
                continue
            if pattern.search(texto):
                marketplaces_detectados.append(nome)
        base.adicionar_fato("marketplaces_detectados", tuple(marketplaces_detectados))
        base.adicionar_fato("tem_link_marketplace", len(marketplaces_detectados) > 0)

        habilitados = self._config.marketplaces_habilitados
        somente_pausados = bool(
            marketplaces_detectados
            and all(m not in habilitados for m in marketplaces_detectados)
        )
        base.adicionar_fato("marketplace_detectado_pausado", somente_pausados)

        frase_bloqueada = self._contem_frase_bloqueada(texto)
        base.adicionar_fato("contem_frase_bloqueada", frase_bloqueada)

        texto_limpo = self._limpar_texto(texto)
        base.adicionar_fato("texto_limpo", texto_limpo)
        base.adicionar_fato("texto_util", bool(texto_limpo.strip()))

        descontos = [int(m.group(1)) for m in _DESCONTO.finditer(texto)]
        maior_desconto = max(descontos) if descontos else 0
        base.adicionar_fato("maior_desconto_percentual", maior_desconto)
        base.adicionar_fato(
            "desconto_alto",
            maior_desconto >= self._config.limiar_prioridade_desconto,
        )

        tem_habilitado = any(m in habilitados for m in marketplaces_detectados)
        base.adicionar_fato("tem_marketplace_habilitado", tem_habilitado)

        return base

    def _limpar_texto(self, texto: str) -> str:
        resultado = texto
        for frase in self._config.frases_bloqueadas:
            if not frase.strip():
                continue
            resultado = re.sub(re.escape(frase.strip()), "", resultado, flags=re.IGNORECASE)
        resultado = re.sub(r"[ \t]+", " ", resultado)
        resultado = re.sub(r"\n\s*\n", "\n\n", resultado)
        return resultado.strip()

    def _contem_frase_bloqueada(self, texto: str) -> bool:
        texto_norm = self._normalizar_comparacao(texto)
        for frase in self._config.frases_bloqueadas:
            frase_norm = self._normalizar_comparacao(frase)
            if frase_norm and frase_norm in texto_norm:
                return True
        return False

    @staticmethod
    def _normalizar_comparacao(texto: str) -> str:
        return unicodedata.normalize("NFKD", texto).lower()