from __future__ import annotations

from triagem_ofertas.regra import Condicao, Regra
from triagem_ofertas.resultado import AcaoTriagem


def regras_padrao() -> list[Regra]:
    """Base de conhecimento declarativa alinhada à triagem do bot de afiliados."""
    return [
        Regra(
            identificador="R01_campanha_aliexpress",
            descricao="Ignorar campanha de moedas da AliExpress.",
            prioridade=100,
            condicoes=(Condicao("campanha_moedas_aliexpress", True),),
            conclusoes=(("acao_triagem", AcaoTriagem.IGNORAR.value),),
        ),
        Regra(
            identificador="R02_loja_magalu",
            descricao="Ignorar links da Magazine Luiza.",
            prioridade=95,
            condicoes=(Condicao("contem_loja_bloqueada_magalu", True),),
            conclusoes=(("acao_triagem", AcaoTriagem.IGNORAR.value),),
        ),
        Regra(
            identificador="R03_frase_bloqueada",
            descricao="Ignorar quando restar trecho de frase bloqueada.",
            prioridade=90,
            condicoes=(Condicao("contem_frase_bloqueada", True),),
            conclusoes=(("acao_triagem", AcaoTriagem.IGNORAR.value),),
        ),
        Regra(
            identificador="R04_marketplace_pausado",
            descricao="Ignorar quando só há links de marketplaces desabilitados.",
            prioridade=85,
            condicoes=(Condicao("marketplace_detectado_pausado", True),),
            conclusoes=(("acao_triagem", AcaoTriagem.IGNORAR.value),),
        ),
        Regra(
            identificador="R05_desconto_alto",
            descricao="Priorizar ofertas com desconto percentual alto.",
            prioridade=50,
            condicoes=(
                Condicao("desconto_alto", True),
                Condicao("tem_marketplace_habilitado", True),
                Condicao("texto_util", True),
            ),
            conclusoes=(("acao_triagem", AcaoTriagem.PRIORIDADE_ALTA.value),),
        ),
        Regra(
            identificador="R06_encaminhar_padrao",
            descricao="Encaminhar ofertas válidas com marketplace habilitado.",
            prioridade=10,
            condicoes=(
                Condicao("tem_marketplace_habilitado", True),
                Condicao("texto_util", True),
                Condicao("desconto_alto", False),
            ),
            conclusoes=(("acao_triagem", AcaoTriagem.ENCAMINHAR.value),),
        ),
    ]