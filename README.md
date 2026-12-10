# Sistema Especialista de Triagem de Ofertas

Projeto da disciplina de **Inteligência Artificial** (IFS — Campus Itabaiana): sistema especialista em Python orientado a objetos que decide se uma mensagem de oferta de afiliados deve ser **ignorada**, **encaminhada** ou marcada com **prioridade alta**, fornecendo explicação auditável das regras disparadas.

Domínio de aplicação inspirado no bot de ofertas (Telegram → conversão de links → WhatsApp), mas este repositório contém **somente o núcleo de IA** (extração de fatos, base de conhecimento e motor de inferência).

## Tema

Inferência em lógica de 1ª ordem — **encadeamento para frente (*forward chaining*)** sobre uma base de regras de produção com resolução de conflitos por prioridade.

## Estrutura do Projeto

```text
sistema-especialista-ofertas/
├── docs/
│   ├── definicao-projeto.md         # Documento formal da Entrega 1 (exportar para PDF)
│   └── integracao-bot-de-ofertas.md # Guia de integração com o bot de afiliados
├── src/triagem_ofertas/
│   ├── __init__.py
│   ├── configuracao.py              # Parâmetros do domínio (ConfiguracaoTriagem)
│   ├── fato.py                      # Classe Fato (nome, valor, origem)
│   ├── regra.py                     # Classes Condicao e Regra
│   ├── base_conhecimento.py         # Memória de trabalho (fatos + regras ordenadas)
│   ├── extrator_fatos.py            # Texto bruto → fatos observáveis
│   ├── motor_inferencia.py          # Forward chaining + explicação
│   ├── regras_padrao.py             # Base declarativa (R01–R06)
│   ├── resultado.py                 # Enum AcaoTriagem e ResultadoTriagem
│   └── sistema.py                   # Fachada SistemaTriagemOfertas
├── tests/
│   ├── test_extrator_fatos.py
│   ├── test_motor_inferencia.py
│   ├── test_regra.py
│   └── test_casos_borda_e_precedencia.py
├── main.py                          # Demonstração em linha de comando
└── pyproject.toml
```

## Requisitos

- Python 3.11+
- `pytest` (para execução dos testes unitários)

## Instalação

```bash
cd sistema-especialista-ofertas
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Execução (Demonstração)

```bash
python main.py
python main.py "40% OFF https://www.amazon.com.br/dp/123"
```

## Testes Unitários

```bash
pytest -v
```

## Exemplo de Uso como Biblioteca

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
assert resultado.regras_disparadas == ("R05_desconto_alto",)
```

---

## Resultados e Análise Crítica

### 1. Base de Regras Implementada

| Regra | Prioridade | Condição Principal | Ação Concluída |
| ----- | ---------- | ------------------ | -------------- |
| `R01_campanha_aliexpress` | 100 | `campanha_moedas_aliexpress == True` | `ignorar` |
| `R02_loja_magalu` | 95 | `contem_loja_bloqueada_magalu == True` | `ignorar` |
| `R03_frase_bloqueada` | 90 | `contem_frase_bloqueada == True` | `ignorar` |
| `R04_marketplace_pausado` | 85 | `marketplace_detectado_pausado == True` | `ignorar` |
| `R05_desconto_alto` | 50 | `desconto_alto == True` e marketplace habilitado e `texto_util == True` | `prioridade_alta` |
| `R06_encaminhar_padrao` | 10 | `desconto_alto == False` e marketplace habilitado e `texto_util == True` | `encaminhar` |

### 2. Exemplos de Execuções Bem-Sucedidas

#### Caso 1: Oferta válida com desconto elevado (Prioridade Alta)
- **Entrada:** `Amazon 40% OFF\nhttps://www.amazon.com.br/dp/B0EXAMPLE`
- **Saída obtida:**
  ```text
  Ação: prioridade_alta
  Motivos:
    - Priorizar ofertas com desconto percentual alto.
  Regras: R05_desconto_alto
  ```
- **Análise:** O extrator identificou `amazon` (habilitado) e `maior_desconto_percentual = 40` (`>= 30`), disparando `R05_desconto_alto`.

#### Caso 2: Precedência de bloqueio sobre desconto alto
- **Entrada:** `55% OFF https://www.magazineluiza.com.br/produto/123`
- **Saída obtida:**
  ```text
  Ação: ignorar
  Motivos:
    - Ignorar links da Magazine Luiza.
  Regras: R02_loja_magalu
  ```
- **Análise:** Embora o desconto seja de `55%`, a regra `R02_loja_magalu` possui prioridade `95` contra `50` de `R05_desconto_alto`, garantindo que lojas bloqueadas nunca sejam encaminhadas.

#### Caso 3: Marketplace temporariamente desabilitado
- **Entrada:** `ML pausado https://produto.mercadolivre.com.br/MLB-123` (com `marketplaces_habilitados={"amazon"}`)
- **Saída obtida:**
  ```text
  Ação: ignorar
  Motivos:
    - Ignorar quando só há links de marketplaces desabilitados.
  Regras: R04_marketplace_pausado
  ```

### 3. Exemplos de Falhas Conhecidas e Limitações do Modelo

Na engenharia de sistemas especialistas baseados em regras determinísticas e regex, compreender onde o sistema falha é parte central da validação:

1. **Falso positivo de desconto (`100%` fora de contexto)**
   - **Entrada:** `Carregador 100% original https://www.amazon.com.br/dp/B0999`
   - **Saída obtida:** `prioridade_alta` (`R05_desconto_alto`)
   - **Por que falhou:** A expressão regular `(\d{1,3})\s*%` captura qualquer número seguido de `%`, sem análise semântica para distinguir `"100% original"` ou `"bateria 100%"` de `"40% OFF"`.
2. **Falso negativo por desconto absoluto em reais (`R$`)**
   - **Entrada:** `De R$ 500 por R$ 250 https://www.amazon.com.br/dp/B0888`
   - **Saída obtida:** `encaminhar` (`R06_encaminhar_padrao`) em vez de `prioridade_alta`
   - **Por que falhou:** O extrator não calcula variação percentual entre preço anterior e preço promocional, dependendo exclusivamente de percentual explícito no texto.
3. **Encurtador de link desconhecido**
   - **Entrada:** `Oferta relâmpago https://bit.ly/oferta-secreta`
   - **Saída obtida:** `ignorar` (sem regras disparadas; fallback padrão do motor)
   - **Por que falhou:** Sem expandir redirecionamentos HTTP (fora do escopo offline do motor), o extrator não identifica o marketplace de destino.

### 4. Possíveis Evoluções Futuras

- Adicionar extração contextual de preços (`De R$ X por R$ Y`) para inferir desconto percentual matematicamente.
- Restringir a regex de desconto a contextos promocionais (ex.: próximo a `OFF`, `desconto`, `cupom`, `baixou`).
- Permitir encadeamento multi-etapas com fatos intermediários (ex.: `categoria_produto`, `urgencia_cupom`) para explorar ainda mais profundidade no *forward chaining*.

---

## Documentação Acadêmica

- Definição do projeto (Entrega 1): [`docs/definicao-projeto.md`](docs/definicao-projeto.md) *(lembre-se de exportar para `docs/definicao-projeto.pdf` no repositório)*.
- Integração com o bot de ofertas: [`docs/integracao-bot-de-ofertas.md`](docs/integracao-bot-de-ofertas.md).
