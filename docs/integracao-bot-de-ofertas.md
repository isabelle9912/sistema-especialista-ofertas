# Integração opcional com o bot de ofertas

Repositório do bot de ofertas (projeto irmão no disco, na pasta em que você clonou o bot).

## Dependência local

Com o venv do bot ativo:

```bash
pip install -e /home/bomba/Projetos/afiliados/sistema-especialista-ofertas
```

## Onde plugar

Substitui ou complementa o bloco inicial de filtros em `process_message` (`bot.py`), mantendo conversão de links e envio inalterados.

## Configuração espelhada

| Bot de ofertas (`.env`) | Sistema especialista |
| ----------------------- | -------------------- |
| `ENABLED_MARKETPLACES` | `ConfiguracaoTriagem.marketplaces_habilitados` |
| `FILTER_KEYWORDS` | `ConfiguracaoTriagem.frases_bloqueadas` |

## Ações

| `AcaoTriagem` | Comportamento no bot |
| ------------- | -------------------- |
| `IGNORAR` | `return` sem encaminhar |
| `ENCAMINHAR` | fluxo atual |
| `PRIORIDADE_ALTA` | fluxo atual + prefixo opcional na mensagem (ex. `🔥`) |