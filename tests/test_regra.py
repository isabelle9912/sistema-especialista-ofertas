from triagem_ofertas.base_conhecimento import BaseConhecimento
from triagem_ofertas.regra import Condicao, Regra


def test_condicao_maior_ou_igual():
    base = BaseConhecimento()
    base.adicionar_fato("maior_desconto_percentual", 30)
    cond = Condicao("maior_desconto_percentual", 25, operador=">=")
    assert cond.satisfeita_por(base) is True


def test_regra_aplica_conclusao():
    base = BaseConhecimento()
    base.adicionar_fato("flag", True)
    regra = Regra(
        identificador="T1",
        descricao="teste",
        condicoes=(Condicao("flag", True),),
        conclusoes=(("derivado", "sim"),),
    )
    assert regra.aplicavel(base) is True
    regra.aplicar(base)
    assert base.obter("derivado") == "sim"