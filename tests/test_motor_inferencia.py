from triagem_ofertas import ConfiguracaoTriagem, SistemaTriagemOfertas
from triagem_ofertas.resultado import AcaoTriagem


def test_encaminhar_amazon_simples():
    sistema = SistemaTriagemOfertas()
    resultado = sistema.avaliar("Notebook https://www.amazon.com.br/dp/ABC")
    assert resultado.acao == AcaoTriagem.ENCAMINHAR
    assert "R06_encaminhar_padrao" in resultado.regras_disparadas


def test_ignorar_magalu():
    resultado = SistemaTriagemOfertas().avaliar(
        "Promo https://www.magazineluiza.com.br/produto/1"
    )
    assert resultado.acao == AcaoTriagem.IGNORAR
    assert "R02_loja_magalu" in resultado.regras_disparadas


def test_prioridade_desconto_alto():
    resultado = SistemaTriagemOfertas().avaliar(
        "50% OFF https://www.amazon.com.br/dp/XYZ"
    )
    assert resultado.acao == AcaoTriagem.PRIORIDADE_ALTA
    assert "R05_desconto_alto" in resultado.regras_disparadas


def test_ignorar_ml_quando_desabilitado():
    config = ConfiguracaoTriagem(marketplaces_habilitados={"amazon"})
    resultado = SistemaTriagemOfertas(config).avaliar(
        "https://produto.mercadolivre.com.br/MLB-999"
    )
    assert resultado.acao == AcaoTriagem.IGNORAR
    assert "R04_marketplace_pausado" in resultado.regras_disparadas


def test_frase_bloqueada():
    config = ConfiguracaoTriagem(frases_bloqueadas=("cupom genérico",))
    texto = "cupom genérico https://www.amazon.com.br/dp/1"
    resultado = SistemaTriagemOfertas(config).avaliar(texto)
    assert resultado.acao == AcaoTriagem.IGNORAR
    assert "R03_frase_bloqueada" in resultado.regras_disparadas


def test_ignorar_campanha_aliexpress():
    resultado = SistemaTriagemOfertas().avaliar(
        "Rescue Coins daily on Aliexpress https://www.amazon.com.br/dp/1"
    )
    assert resultado.acao == AcaoTriagem.IGNORAR
    assert "R01_campanha_aliexpress" in resultado.regras_disparadas


def test_limiar_desconto_29_encaminha_30_prioriza():
    sistema = SistemaTriagemOfertas()
    abaixo = sistema.avaliar("29% OFF https://www.amazon.com.br/dp/ABC")
    assert abaixo.acao == AcaoTriagem.ENCAMINHAR
    assert "R06_encaminhar_padrao" in abaixo.regras_disparadas

    no_limiar = sistema.avaliar("30% OFF https://www.amazon.com.br/dp/ABC")
    assert no_limiar.acao == AcaoTriagem.PRIORIDADE_ALTA
    assert "R05_desconto_alto" in no_limiar.regras_disparadas


def test_mensagem_sem_link_e_ignorada():
    resultado = SistemaTriagemOfertas().avaliar("oferta imperdível sem url")
    assert resultado.acao == AcaoTriagem.IGNORAR
    assert resultado.regras_disparadas == ()
