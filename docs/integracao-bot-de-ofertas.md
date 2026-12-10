# Integração com o bot de ofertas

O bot funcional está em `../boot-afiliados` (ao lado deste repositório). `process_message`, em `bot.py`, chama `decidir_encaminhamento` de `triagem_bot.py` depois de normalizar o texto e antes de converter links.

## Dependência local

Com o venv do bot ativo:

```bash
pip install -e ../sistema-especialista-ofertas
```

Se o pacote não estiver instalado, `triagem_bot.py` também encontra o código em `../sistema-especialista-ofertas/src`.

## Demonstração sem Telegram

Na pasta do bot:

```bash
python demo_triagem.py
```

Esse comando usa a mesma função do `process_message` e imprime as quatro decisões da apresentação. Não converte link e não envia mensagem.

## Configuração espelhada

| Bot de ofertas (`.env`) | Sistema especialista |
| ----------------------- | -------------------- |
| `ENABLED_MARKETPLACES` | `ConfiguracaoTriagem.marketplaces_habilitados` |
| `FILTER_KEYWORDS` | `ConfiguracaoTriagem.frases_bloqueadas` |

Uma frase em `FILTER_KEYWORDS` faz a regra R03 ignorar a mensagem inteira. No bot antigo, essa frase só era apagada do texto.

## Ações

| `AcaoTriagem` | Comportamento no bot |
| ------------- | -------------------- |
| `IGNORAR` | `return` sem encaminhar |
| `ENCAMINHAR` | fluxo atual, com o texto já limpo |
| `PRIORIDADE_ALTA` | fluxo atual, com prefixo `🔥` |
