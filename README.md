# Sistema Especialista de Triagem de Ofertas

**Trio:** Isabelle, Éric e Vitório.

Projeto da disciplina de **Inteligência Artificial**: sistema especialista em Python que decide se uma mensagem de oferta de afiliados deve ser ignorada, encaminhada ou priorizada.

Domínio de aplicação inspirado no bot de ofertas (Telegram → conversão de links → WhatsApp), mas este repositório contém **somente o motor de IA** (fatos, regras e inferência).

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
docs/definicao-projeto.pdf
docs/roteiro-apresentacao.md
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

## Resultados

Saída real de `python main.py`:

```
Mensagem:
Notebook https://www.amazon.com.br/dp/B0EXAMPLE
Ação: encaminhar
Motivos:
  - Encaminhar ofertas válidas com marketplace habilitado.
Regras: R06_encaminhar_padrao
------------------------------------------------------------
Mensagem:
50% OFF https://www.amazon.com.br/dp/B0EXAMPLE
Ação: prioridade_alta
Motivos:
  - Priorizar ofertas com desconto percentual alto.
Regras: R05_desconto_alto
------------------------------------------------------------
Mensagem:
Magalu https://www.magazineluiza.com.br/produto/123
Ação: ignorar
Motivos:
  - Ignorar links da Magazine Luiza.
Regras: R02_loja_magalu
------------------------------------------------------------
Mensagem:
70% OFF bit.ly/oferta
Ação: ignorar
```

| Entrada | Ação | Regra |
| ------- | ---- | ----- |
| Notebook + link Amazon | `encaminhar` | R06 |
| 50% + Amazon | `prioridade_alta` | R05 |
| Link Magalu | `ignorar` | R02 |
| ML com só Amazon habilitado | `ignorar` | R04 |
| 70% em `bit.ly/oferta` | `ignorar` | nenhuma |

O último caso é uma falha conhecida: o desconto de 70% aparece no texto, mas `bit.ly` não é um domínio cadastrado. Sem marketplace habilitado, R05 e R06 não disparam e nenhuma regra explica a decisão. O mesmo acontece com mensagem sem link.

Mensagem sem `%` explícito também não ganha prioridade alta: 29% na Amazon encaminha (R06); a partir de 30% prioriza (R05).

## Documentação acadêmica

Definição do projeto: [docs/definicao-projeto.md](docs/definicao-projeto.md) e [docs/definicao-projeto.pdf](docs/definicao-projeto.pdf).

Roteiro da demonstração: [docs/roteiro-apresentacao.md](docs/roteiro-apresentacao.md).

Integração com o bot: [docs/integracao-bot-de-ofertas.md](docs/integracao-bot-de-ofertas.md). Na pasta do bot, `python demo_triagem.py` mostra as quatro decisões sem abrir o Telegram.

Teste real (Telegram → triagem → WhatsApp): [docs/teste-real-com-bot.md](docs/teste-real-com-bot.md).

## Licença

Uso acadêmico — ajustar conforme orientação da instituição.