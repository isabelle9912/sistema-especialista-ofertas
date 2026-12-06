# Integração opcional com o BlueBot

Repositório do bot: `BlueBot` (BootAfiliados).

## Dependência local

Com o venv do bot ativo:

```bash
pip install -e /home/bomba/Projetos/afiliados/sistema-especialista-ofertas
```

## Onde plugar

Substitui ou complementa o bloco inicial de filtros em `process_message` (`bot.py`), mantendo conversão de links e envio inalterados.

## Configuração espelhada

| BlueBot (`.env`) | Sistema especialista |
| ---------------- | -------------------- |
| `ENABLED_MARKETPLACES` | `ConfiguracaoTriagem.marketplaces_habilitados` |
| `FILTER_KEYWORDS` | `ConfiguracaoTriagem.frases_bloqueadas` |

## Ações

| `AcaoTriagem` | Comportamento no bot |
| ------------- | -------------------- |
| `IGNORAR` | `return` sem encaminhar |
| `ENCAMINHAR` | fluxo atual |
| `PRIORIDADE_ALTA` | fluxo atual + prefixo opcional na mensagem (ex. `🔥`) |