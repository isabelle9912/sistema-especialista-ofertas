# Definição do projeto — Sistema Especialista de Triagem de Ofertas

**Disciplina:** Inteligência Artificial  
**Tema:** Inferência em lógica de 1ª ordem (sistema especialista)  
**Dupla:** _(preencher nomes)_  
**Data:** 26/11/2026  

## 1. Problema

Grupos de Telegram usados para divulgação de ofertas misturam mensagens úteis (links de produtos com desconto) com ruído: campanhas de moedas, cupons genéricos, lojas fora da política do canal e links de marketplaces temporariamente desabilitados.

O objetivo é **decidir automaticamente** se uma mensagem deve ser **ignorada**, **encaminhada** ou marcada com **prioridade alta**, com explicação auditável (quais regras dispararam).

## 2. Escopo

- **Entrada:** texto bruto de uma mensagem (como recebida do Telegram).
- **Saída:** `acao_triagem` (`ignorar`, `encaminhar`, `prioridade_alta`), motivos e rastreio de regras.
- **Fora do escopo deste repositório:** conversão de links de afiliado, envio ao WhatsApp (isso permanece no projeto **BlueBot** / BootAfiliados).

## 3. Arquitetura (UML simplificado)

```mermaid
classDiagram
    class Fato {
        +str nome
        +Any valor
        +str origem
    }
    class Condicao {
        +str fato
        +Any valor
        +str operador
        +satisfeita_por(BaseConhecimento)
    }
    class Regra {
        +str identificador
        +tuple condicoes
        +tuple conclusoes
        +aplicavel()
        +aplicar()
    }
    class BaseConhecimento {
        +adicionar_fato()
        +obter()
        +cadastrar_regra()
    }
    class ExtratorFatos {
        +extrair(texto)
    }
    class MotorInferencia {
        +inferir()
    }
    class SistemaTriagemOfertas {
        +avaliar(texto)
    }
    Regra --> Condicao
    BaseConhecimento --> Fato
    BaseConhecimento --> Regra
    MotorInferencia --> BaseConhecimento
    ExtratorFatos --> BaseConhecimento
    SistemaTriagemOfertas --> ExtratorFatos
    SistemaTriagemOfertas --> MotorInferencia
```

## 4. Estratégia de inferência

**Encadeamento para frente (forward chaining):**

1. O `ExtratorFatos` instancia fatos observáveis a partir do texto (links, descontos, flags de bloqueio).
2. O `MotorInferencia` percorre as regras por prioridade até estabilizar ou concluir `ignorar`.
3. Regras de bloqueio (prioridade alta numérica) prevalecem sobre encaminhamento.

## 5. Integração futura com o BlueBot

No `bot.py`, após normalizar o texto e **antes** de converter links:

```python
from triagem_ofertas import ConfiguracaoTriagem, SistemaTriagemOfertas
from triagem_ofertas.resultado import AcaoTriagem

sistema = SistemaTriagemOfertas(ConfiguracaoTriagem(
    marketplaces_habilitados=ENABLED_MARKETPLACES,
    frases_bloqueadas=tuple(filters),
))
resultado = sistema.avaliar(msg.raw_text)
if resultado.acao == AcaoTriagem.IGNORAR:
    print(resultado.motivos)
    return
```

Instalação sugerida no ambiente do bot: `pip install -e /caminho/para/sistema-especialista-ofertas`.

## 6. Limitações conhecidas

- Extração de fatos usa padrões regex; mensagens muito formatadas ou links encurtados incomuns podem não ser classificados.
- Não há aprendizado: novas políticas exigem novas regras ou ajuste de configuração.
- Desconto inferido apenas por padrões `NN%` no texto.

## 7. Referência

RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*. 4. ed. Elsevier.