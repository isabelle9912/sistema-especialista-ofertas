# Roteiro da demonstração (cerca de 4 minutos)

**Trio:** Isabelle, Éric e Vitório.  
Falar nesta ordem. A demo é `python main.py` na raiz do repositório.

## 1. Problema

Grupos de ofertas misturam link útil com ruído: Magazine Luiza, campanha de moedas da AliExpress, marketplace pausado. O sistema decide `ignorar`, `encaminhar` ou `prioridade_alta` e diz qual regra disparou.

## 2. Tema

Sistema especialista com encadeamento para frente (Russell e Norvig). O extrator coloca fatos observáveis na base. O motor percorre as regras da maior prioridade para a menor e para quando a ação é `ignorar`. Bloqueio (prioridade 85 a 100) ganha de prioridade alta (50) e de encaminhar (10).

Regras em `src/triagem_ofertas/regras_padrao.py`:

- **R01** — campanha de moedas da AliExpress → `ignorar`
- **R02** — Magazine Luiza → `ignorar`
- **R03** — frase bloqueada na configuração → `ignorar`
- **R04** — só há link de marketplace desabilitado → `ignorar`
- **R05** — desconto de pelo menos 30% e marketplace habilitado → `prioridade_alta`
- **R06** — marketplace habilitado, texto útil e desconto abaixo de 30% → `encaminhar`

## 3. Classes

Apontar o arquivo ao falar:

- `fato.py` — `Fato`
- `regra.py` — `Condicao` e `Regra`
- `base_conhecimento.py` — `BaseConhecimento`
- `extrator_fatos.py` — `ExtratorFatos` (o texto vira fato)
- `motor_inferencia.py` — `MotorInferencia` (o laço de inferência)
- `sistema.py` — `SistemaTriagemOfertas` (fachada: extrai e chama o motor)

## 4. Demo ao vivo

```bash
python main.py
```

Quatro saídas, nesta ordem:

1. Notebook com link da Amazon, sem desconto alto → `encaminhar` (R06).
2. `50% OFF` com link da Amazon → `prioridade_alta` (R05).
3. Link da Magalu → `ignorar` (R02).
4. **Falha:** `70% OFF bit.ly/oferta` → `ignorar`, sem regra disparada. O extrator só reconhece os domínios cadastrados. Não há marketplace habilitado, então R05 e R06 não disparam. O desconto sozinho não basta.

## 5. Limitação

O sistema não aprende política nova. Política nova é regra nova ou ajuste de `ConfiguracaoTriagem`. Desconto só conta se o texto tiver o padrão `NN%`.

Se perguntarem do Mercado Livre pausado: com só a Amazon habilitada, um link do Mercado Livre cai em `ignorar` pela R04 (`test_ignorar_ml_quando_desabilitado`). O bot ainda recusa o link cru de um marketplace desligado, mesmo que outra loja da mensagem esteja habilitada.

## 6. Integração com o bot

Na pasta `boot-afiliados`, o `process_message` chama `decidir_encaminhamento` antes de converter o link. Para mostrar isso sem abrir o Telegram:

```bash
cd ../boot-afiliados
python demo_triagem.py
```

`ignorar` não segue. `encaminhar` seguiria para a conversão. `prioridade_alta` seguiria com `🔥` na frente do texto.

## 7. Teste real (opcional)

Se quiser mostrar produção em vez só da demo: [teste-real-com-bot.md](teste-real-com-bot.md) — quatro mensagens reais, logs do terminal e tabela para slide (ignorar sem regra, R04 AliExpress, R06 Amazon + WhatsApp).
