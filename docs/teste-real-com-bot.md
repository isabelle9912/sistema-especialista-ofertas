# Teste real integrado ao bot (dezembro/2025)

Registro de um teste de ponta a ponta: mensagens chegando pelo **Telegram**, decisão do **sistema especialista** (`decidir_encaminhamento`) e envio ao **WhatsApp** quando a ação é `encaminhar` ou `prioridade_alta`.

Use este documento na apresentação depois da demo com `python main.py` ou da seção de integração (`demo_triagem.py`).

## Contexto

- Bot em `boot-afiliados`: triagem antes da conversão de links e do envio.
- Configuração típica do teste: **Amazon habilitada**; **AliExpress (e outros) desabilitados** na triagem.
- Quatro mensagens reais, na ordem em que chegaram.

## Resumo para o slide

| # | Oferta (resumo) | Ação | Regra |
|---|-----------------|------|-------|
| 1 | Fonte XPG Kyber 750W (texto + preço, sem link de loja cadastrada) | `ignorar` | — |
| 2 | Processador Intel Ultra 5 (`eioferta.com.br`) | `ignorar` | — |
| 3 | Controle 8BitDo (links AliExpress + cupom) | `ignorar` | **R04** |
| 4 | Smart TV LG 50" (link Amazon) | `encaminhar` | **R06** → link afiliado → WhatsApp |

Mensagens **1 e 2** não disparam regra nomeada: não há marketplace **habilitado** reconhecido no texto, então R05/R06 não aplicam; bloqueios (R01–R04) também não casam. O motor retorna `ignorar` sem regra explicativa — o mesmo tipo de “falha silenciosa” da demo com `bit.ly` (ver roteiro, item 4).

Mensagem **3** cai na **R04**: só links de marketplaces desabilitados (AliExpress).

Mensagem **4** é o fluxo completo de sucesso: **R06**, geração do link Amazon, repasse ao grupo no WhatsApp.

## Casos em detalhe

### 1. Fonte de alimentação — ignorar (sem regra)

- Texto com preço “De/Por” e **34% OFF**, mas **sem URL** de Amazon, ML, Shopee ou domínio cadastrado.
- **Ação:** `ignorar` | **Regras:** nenhuma  
- **Mensagem no terminal:** `Message ignored by the expert system.`

### 2. Processador Intel — ignorar (sem regra)

- Link curto em **agregador** (`eioferta.com.br`), não mapeado como marketplace na `ConfiguracaoTriagem`.
- **Ação:** `ignorar` | **Regras:** nenhuma  
- Mesmo efeito: não encaminha; evita ruído de links que o bot não converte nesse pipeline.

### 3. Controle AliExpress — ignorar (R04)

- Cupom, moedas no app e **dois links AliExpress**.
- Com AliExpress **desabilitado**, o extrator marca que só há lojas pausadas.
- **Ação:** `ignorar`  
- **Motivo:** *Ignorar quando só há links de marketplaces desabilitados.*  
- **Regras:** `R04_marketplace_pausado`

### 4. Smart TV Amazon — encaminhar (R06) e WhatsApp

- Link direto **amazon.com.br** com tag de afiliado.
- **Ação:** `encaminhar`  
- **Motivo:** *Encaminhar ofertas válidas com marketplace habilitado.*  
- **Regras:** `R06_encaminhar_padrao`  
- Em seguida: conversão do link no Chrome (perfil `.local/chrome-ml`), substituição do link e **envio ao WhatsApp**.

## Logs do terminal (teste real)

Trecho formatado a partir do log do bot (ícones e quebras mantidos para leitura em voz alta ou projeção).

```
💬 Message received:
Fonte XPG Kyber 750W 80 Plus Gold PFC Ativo Cabo Fixo Preta - KYBER750G-BKCBR

De: R$ 563
Por: R$ 369,46 34% OFF

Ação: ignorar
Regras: nenhuma
⚠️ Message ignored by the expert system.

────────────────────────────────────────

💬 Message received:
🔥 Processador Intel Ultra 5 225F 4.9GHz 10 Cores LGA 1851

💰 R$ 499
✅ LINK: https://eioferta.com.br/8f0577-vin-Terabyte

Ação: ignorar
Regras: nenhuma
⚠️ Message ignored by the expert system.

────────────────────────────────────────

💬 Message received:
⚡ Controle Sem Fio 8BitDo Ultimate 2 para PC e Android com Joysticks TMR

De: R$ 313,24
✅ Por: R$ 211,00 🔥 32% OFF
🪙 Com moedas no app
🎟 Cupom: TDP2

🔗 Link:
Pelo app: https://s.click.aliexpress.com/e/_c306lNx3
Pelo site: https://s.click.aliexpress.com/e/_c37UyMfJ

Ação: ignorar
Motivos:
  - Ignorar quando só há links de marketplaces desabilitados.
Regras: R04_marketplace_pausado
⚠️ Message ignored by the expert system.

────────────────────────────────────────

💬 Message received:
🔥 Smart TV 50" LG 50AU801C0SA 4K HDR10 UHD

💰 R$ 2398
✅ LINK DO PRODUTO: https://www.amazon.com.br/dp/B0FRHV3HCG?tag=kleitostech-20&linkCode=ll1&language=pt_BR&ref_=as_li_ss_tl

Ação: encaminhar
Motivos:
  - Encaminhar ofertas válidas com marketplace habilitado.
Regras: R06_encaminhar_padrao
🔗 Generating Amazon affiliate link for: https://www.amazon.com.br/dp/B0FRHV3HCG?tag=kleitostech-20&linkCode=ll1&language=pt_BR&ref_=as_li_ss_tl
[Amazon] Chrome profile: /Users/macbook/Downloads/boot-afiliados/.local/chrome-ml
✅ Amazon affiliate link replaced!
✅ Sending filtered message:
🔥 Smart TV 50" LG 50AU801C0SA 4K HDR10 UHD

💰 R$ 2398
✅ LINK DO PRODUTO: https://link.amazon/B0954Pgvk

✅ Message sent to WhatsApp!
```

## Frases prontas para a banca

1. **“O especialista filtra antes do custo de abrir o navegador.”** Três mensagens morreram na triagem; só a Amazon passou.
2. **“A regra aparece no log.”** R04 no AliExpress pausado; R06 na TV — rastreável para auditoria.
3. **“Sem marketplace habilitado no texto, não encaminhamos.”** Casos 1 e 2 mostram que desconto alto sozinho não basta se o link não for de loja habilitada (alinhado aos testes unitários e ao caso `bit.ly` da demo).

## Relacionados

- Roteiro da apresentação: [roteiro-apresentacao.md](roteiro-apresentacao.md) (seções 4 e 6).
- Integração no bot: [integracao-bot-de-ofertas.md](integracao-bot-de-ofertas.md).