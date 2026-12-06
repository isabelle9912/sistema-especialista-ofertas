from __future__ import annotations

from triagem_ofertas.base_conhecimento import BaseConhecimento
from triagem_ofertas.resultado import AcaoTriagem, ResultadoTriagem


class MotorInferencia:
    """Encadeamento para frente: aplica regras até não haver novas conclusões."""

    MAX_ITERACOES = 64

    def inferir(self, base: BaseConhecimento) -> ResultadoTriagem:
        motivos: list[str] = []
        for _ in range(self.MAX_ITERACOES):
            progresso = False
            for regra in base.regras():
                if not regra.aplicavel(base):
                    continue
                if self._conclusao_ja_satisfeita(regra, base):
                    continue
                regra.aplicar(base)
                motivos.append(regra.descricao)
                progresso = True
                if base.obter("acao_triagem") == AcaoTriagem.IGNORAR.value:
                    return self._montar_resultado(base, motivos)
            if not progresso:
                break

        if not base.possui("acao_triagem"):
            if base.obter("tem_marketplace_habilitado") and base.obter("texto_util"):
                base.adicionar_fato(
                    "acao_triagem",
                    AcaoTriagem.ENCAMINHAR.value,
                    origem="motor:padrao",
                )
                motivos.append("Oferta com marketplace habilitado e texto útil.")
            elif base.obter("tem_link_marketplace") and not base.obter("texto_util"):
                base.adicionar_fato(
                    "acao_triagem",
                    AcaoTriagem.IGNORAR.value,
                    origem="motor:padrao",
                )
                motivos.append("Mensagem sem conteúdo útil após limpeza.")

        return self._montar_resultado(base, motivos)

    def _conclusao_ja_satisfeita(self, regra, base: BaseConhecimento) -> bool:
        for nome, valor in regra.conclusoes:
            if not base.possui(nome):
                return False
            if base.obter(nome) != valor:
                return False
        return True

    def _montar_resultado(
        self, base: BaseConhecimento, motivos: list[str]
    ) -> ResultadoTriagem:
        acao_bruta = base.obter("acao_triagem", AcaoTriagem.IGNORAR.value)
        try:
            acao = AcaoTriagem(acao_bruta)
        except ValueError:
            acao = AcaoTriagem.IGNORAR

        return ResultadoTriagem(
            acao=acao,
            motivos=tuple(motivos),
            fatos=base.fatos_como_dict(),
            regras_disparadas=tuple(base.regras_disparadas()),
        )