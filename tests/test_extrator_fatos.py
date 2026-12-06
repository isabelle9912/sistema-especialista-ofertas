from triagem_ofertas import ConfiguracaoTriagem
from triagem_ofertas.extrator_fatos import ExtratorFatos


def test_detecta_amazon_e_desconto():
    extrator = ExtratorFatos(ConfiguracaoTriagem())
    base = extrator.extrair("Super oferta 45% https://www.amazon.com.br/dp/123")
    assert base.obter("tem_marketplace_habilitado") is True
    assert base.obter("maior_desconto_percentual") == 45
    assert base.obter("desconto_alto") is True


def test_marketplace_pausado():
    config = ConfiguracaoTriagem(marketplaces_habilitados={"amazon"})
    base = ExtratorFatos(config).extrair("https://produto.mercadolivre.com.br/MLB-1")
    assert base.obter("marketplace_detectado_pausado") is True


def test_magalu_bloqueado():
    base = ExtratorFatos().extrair("https://www.magazineluiza.com.br/p/1")
    assert base.obter("contem_loja_bloqueada_magalu") is True