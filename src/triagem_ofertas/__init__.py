"""Sistema especialista para triagem de mensagens de ofertas de afiliados."""

from triagem_ofertas.configuracao import ConfiguracaoTriagem
from triagem_ofertas.extrator_fatos import ExtratorFatos
from triagem_ofertas.motor_inferencia import MotorInferencia
from triagem_ofertas.resultado import AcaoTriagem, ResultadoTriagem
from triagem_ofertas.sistema import SistemaTriagemOfertas

__all__ = [
    "AcaoTriagem",
    "ConfiguracaoTriagem",
    "ExtratorFatos",
    "MotorInferencia",
    "ResultadoTriagem",
    "SistemaTriagemOfertas",
]