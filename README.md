# Sistema Especialista de Triagem de Ofertas

Projeto da disciplina de **Inteligência Artificial**: sistema especialista em Python que decide se uma mensagem de oferta de afiliados deve ser ignorada, encaminhada ou priorizada.

Domínio de aplicação inspirado no [bot de ofertas](../BlueBot) (Telegram → conversão de links → WhatsApp), mas este repositório contém **somente o motor de IA** (fatos, regras e inferência).

## Tema

Inferência em lógica de 1ª ordem — **encadeamento para frente** sobre uma base de produção.

## Estrutura

```
src/triagem_ofertas/
  fato.py              # Classe Fato
  regra.py             # Condicao, Regra
  base_conhecimento.py # Fatos + regras em memória
  extrator_fatos.py    # Texto → fatos observáveis
  motor_inferencia.py  # Forward chaining
  regras_padrao.py     # Regras do domínio (R01–R06)
  sistema.py           # Fachada SistemaTriagemOfertas
tests/                 # Testes unitários
docs/definicao-projeto.md
```

## Requisitos

- Python 3.11+
- `pytest` (desenvolvimento)

## Instalação

```bash
cd sistema-especialista-ofertas
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Execução (demo)

```bash
python main.py
python main.py "40% OFF https://www.amazon.com.br/dp/123"
```

## Testes

```bash
pytest
```

## Exemplo de uso na biblioteca

```python
from triagem_ofertas import ConfiguracaoTriagem, SistemaTriagemOfertas
from triagem_ofertas.resultado import AcaoTriagem

sistema = SistemaTriagemOfertas(
    ConfiguracaoTriagem(
        marketplaces_habilitados={"amazon", "mercadolivre"},
        frases_bloqueadas=("Show more",),
    )
)
resultado = sistema.avaliar("50% https://www.amazon.com.br/dp/1")
assert resultado.acao == AcaoTriagem.PRIORIDADE_ALTA
```

## Resultados (amostra)

| Entrada resumida | Ação | Regra principal |
| ---------------- | ---- | --------------- |
| Link Amazon válido | `encaminhar` | R06 |
| 50% + Amazon | `prioridade_alta` | R05 |
| Link Magalu | `ignorar` | R02 |
| ML com marketplace só Amazon habilitado | `ignorar` | R04 |

Falhas típicas: mensagens sem `%` explícito não ganham prioridade alta; links fora dos padrões regex não contam como marketplace.

## Documentação acadêmica

Ver [docs/definicao-projeto.md](docs/definicao-projeto.md) (exportar para PDF para a Entrega 1).

Integração opcional com o bot: [docs/integracao-bot-de-ofertas.md](docs/integracao-bot-de-ofertas.md).

## Licença

Uso acadêmico — ajustar conforme orientação da instituição.