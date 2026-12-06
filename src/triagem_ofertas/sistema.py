from __future__ import annotations

from triagem_ofertas.base_conhecimento import BaseConhecimento
from triagem_ofertas.configuracao import ConfiguracaoTriagem
from triagem_ofertas.extrator_fatos import ExtratorFatos
from triagem_ofertas.motor_inferencia import MotorInferencia
from triagem_ofertas.regras_padrao import regras_padrao
from triagem_ofertas.resultado import ResultadoTriagem


class SistemaTriagemOfertas:
    """Fachada do sistema especialista: extração + base de regras + inferência."""

    def __init__(self, configuracao: ConfiguracaoTriagem | None = None) -> None:
        self._config = configuracao or ConfiguracaoTriagem()
        self._extrator = ExtratorFatos(self._config)
        self._motor = MotorInferencia()
        self._base_template = BaseConhecimento()
        self._base_template.cadastrar_regras(regras_padrao())

    def avaliar(self, texto_mensagem: str) -> ResultadoTriagem:
        base = BaseConhecimento()
        base.cadastrar_regras(self._base_template.regras())
        self._extrator.extrair(texto_mensagem, base)
        return self._motor.inferir(base)