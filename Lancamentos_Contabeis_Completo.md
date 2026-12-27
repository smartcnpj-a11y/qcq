# Lançamentos Contábeis: guia completo de débito e crédito

Comércio, serviços, indústria, societário, folha, tributos e operações especiais. Atualizado em 23/12/2026.

**364 operações, 525 partidas.** Débito = crédito conferido por script em todas as partidas.

## Como ler

- `D` débito, `C` crédito. Entre colchetes, o grupo da conta:
  - `AC` ativo circulante · `ANC` ativo não circulante · `PC` passivo circulante · `PNC` passivo não circulante · `PL` patrimônio líquido
  - `REC` receita · `DED` dedução da receita · `CUS` custo · `DES` despesa · `ARE` apuração do resultado
  - `TRANS` conta transitória · `COMP` controle (compensação)
  - Conta com sinal `(-)` é redutora do seu grupo.
- **Os valores são ilustrativos**, inclusive alíquotas de ICMS (18%) e ISS (5%). Use a estrutura, não o número.
- Os nomes de conta são sugestões: mapeie para o plano de contas de cada cliente.

**Origem de cada lançamento**

| Selo | Significado | Qtde |
|---|---|---:|
| 🟦 Já ensinado | Está nas suas skills, documentos ou conversas | 119 |
| 🟩 Pesquisado agora | Regra ou estrutura conferida na internet nesta edição | 49 |
| ⬜ Complementado | Montado a partir das normas citadas, **sem reabrir o texto oficial agora** | 196 |

> Nos itens ⬜, confirme artigo e vigência antes de usar em defesa, parecer ou retificação.

## Qual norma a empresa segue

| Porte (receita bruta anual) | Norma do CFC |
|---|---|
| Até R$ 4,8 milhões | NBC TG 1002 (microentidades) |
| Acima disso, pequena empresa | NBC TG 1001 |
| Média empresa | NBC TG 1000 |
| Grande porte ou companhia aberta | Normas completas (NBC TG / CPC) |

A norma muda alguns lançamentos: arrendamento, AVP, impairment, desenvolvimento de software e tributos diferidos são simplificados ou dispensados nas menores. Aqui usei as normas completas como referência.

## Checklist de qualquer lançamento (ITG 2000 (R1), item 6)

1. Data do **fato**, não do pagamento.
2. Conta devedora e conta credora.
3. Valor.
4. Histórico com a essência: o quê, de quem, documento e competência.
5. Documento hábil arquivado.

**Modelo de histórico:** `[Operação] - [NF/contrato nº] - [parte] - ref. [mês/ano]`

**Lógica rápida**

| Natureza | Aumenta com | Diminui com |
|---|---|---|
| Ativo, custo, despesa | D | C |
| Passivo, PL, receita | C | D |
| Contas redutoras | lado oposto ao do grupo | |

## Do extrato bancário ao lançamento

| O que aparece no extrato | Débito | Crédito | Antes de lançar |
|---|---|---|---|
| Pix/TED recebido com nota | Bancos | Clientes | Casar com a NF; a receita já nasceu na nota |
| Pix/TED recebido sem nota | Bancos | Créditos a Identificar | Confirmar com o cliente |
| Repasse de cartão | Bancos + Taxa de Cartão | Cartões a Receber | Conferir bruto e taxa (2.36) |
| DAS | Simples a Recolher | Bancos | Conferir com o PGDAS |
| DARF / FGTS | Tributo a Recolher | Bancos | Conferir com DCTFWeb / FGTS Digital |
| Boleto de fornecedor | Fornecedores | Bancos | A despesa ou o estoque já nasceu na nota |
| Transferência ao sócio | Pró-labore a Pagar, Lucros a Distribuir ou Mútuo | Bancos | Perguntar a natureza; nunca presumir |
| Aporte do sócio | Bancos | Capital a Integralizar, AFAC ou Empréstimo de Sócio | Pedir contrato |
| Parcela de empréstimo | Empréstimos + Juros a Pagar | Bancos | Separar principal e juros |
| Tarifa | Tarifas Bancárias | Bancos | |
| Saída sem identificação | Débitos a Identificar | Bancos | 6.08 |

## Índice

- [1. Societário e patrimônio líquido](#1-societário-e-patrimônio-líquido) (58)
- [2. Comércio](#2-comércio) (60)
- [3. Serviços](#3-serviços) (24)
- [4. Indústria e custos](#4-indústria-e-custos) (23)
- [5. Imobilizado, intangível e investimentos](#5-imobilizado-intangível-e-investimentos) (38)
- [6. Financeiro](#6-financeiro) (36)
- [7. Despesas do dia a dia, contratos e provisões](#7-despesas-do-dia-a-dia-contratos-e-provisões) (29)
- [8. Tributos sobre o lucro, Simples e parcelamentos](#8-tributos-sobre-o-lucro-simples-e-parcelamentos) (19)
- [9. Folha de pagamento e pessoal](#9-folha-de-pagamento-e-pessoal) (38)
- [10. Reforma tributária: IBS e CBS](#10-reforma-tributária-ibs-e-cbs) (14)
- [11. Operações especiais e setores](#11-operações-especiais-e-setores) (25)
- [Correções em relação ao material anterior](#correções-em-relação-ao-material-anterior)
- [Pontos a confirmar](#pontos-a-confirmar)
- [Rotina de fechamento](#rotina-de-fechamento)
- [Fontes](#fontes)

---

## 1. Societário e patrimônio líquido


### Constituição e capital


#### 1.01 Subscrição do capital (contrato registrado)

```
D  (-) Capital Social a Integralizar [PL]  100.000,00
C  Capital Social Subscrito [PL]  100.000,00
```

*⬜ Complementado · Base: CC art. 1.052 e 1.055; Lei 6.404/1976 art. 182*


#### 1.02 Integralização em dinheiro

```
D  Bancos Conta Movimento [AC]  60.000,00
C  (-) Capital Social a Integralizar [PL]  60.000,00
```

> O depósito precisa sair da conta do sócio para a conta da PJ. "Integralização em caixa" sem lastro é ponto clássico de questionamento.

*⬜ Complementado · Base: CC art. 1.052*


#### 1.03 Integralização com bens (veículo, máquina, imóvel)

```
D  Imobilizado - Veículos / Máquinas / Imóveis [ANC]  40.000,00
C  (-) Capital Social a Integralizar [PL]  40.000,00
```

> Na LTDA os sócios respondem solidariamente por 5 anos pela estimação do bem. PF pode transferir pelo valor da DIRPF ou de mercado; acima da DIRPF há ganho de capital. Imóvel: verificar ITBI.

*⬜ Complementado · Base: CC art. 1.055, § 1º; Lei 9.249/1995 art. 23*


#### 1.04 Integralização com estoque ou créditos

```
D  Estoque de Mercadorias [AC]  15.000,00
D  Títulos a Receber [AC]  5.000,00
C  (-) Capital Social a Integralizar [PL]  20.000,00
```

> Sócio que integraliza com crédito responde pela solvência do devedor. Na LTDA é vedada contribuição em prestação de serviços (art. 1.055, § 2º).

*⬜ Complementado · Base: CC art. 1.005 e 1.055*


#### 1.05 Despesas de abertura pagas pelo sócio e reembolsáveis

```
D  Despesas Legais e de Registro [DES]  1.200,00
C  Sócios Conta Corrente (reembolso) [PC]  1.200,00
```

> Regra registrada no seu material: a taxa cobrada pelo escritório na abertura não entra na contabilidade do cliente; taxas municipais só a partir do 2º ano. Só vale se o gasto foi mesmo do sócio, e não da empresa.

*⬜ Complementado · Base: CPC 04 (despesa pré-operacional não é ativo)*


### Aumento de capital


#### 1.06 Aumento com novo aporte em dinheiro

```
// Na alteração contratual
D  (-) Capital Social a Integralizar [PL]  50.000,00
C  Capital Social Subscrito [PL]  50.000,00
// No depósito
D  Bancos Conta Movimento [AC]  50.000,00
C  (-) Capital Social a Integralizar [PL]  50.000,00
```

> LTDA só aumenta o capital depois de integralizado o anterior (art. 1.081).

*⬜ Complementado · Base: CC art. 1.081*


#### 1.07 Aumento com lucros acumulados ou reservas

```
D  Lucros Acumulados / Reservas de Lucros [PL]  80.000,00
C  Capital Social [PL]  80.000,00
```

> ⚠️ Desde 2026 a RFB trata a capitalização como "emprego" do lucro: acima de R$ 50 mil por sócio PF no mês, 10% de IRRF. Exceção: lucros até 2025 com distribuição aprovada até 31/12/2025. Nunca capitalizar lucro inexistente (regra R9 da sua skill).

*🟩 Pesquisado agora · Base: Lei 15.270/2025; Perguntas e Respostas RFB sobre lucros e dividendos*


#### 1.08 Aumento com empréstimo de sócio (conversão de mútuo)

```
D  Empréstimos de Sócios [PNC]  30.000,00
C  Capital Social [PL]  30.000,00
```

*⬜ Complementado · Base: CC art. 1.081; CPC 39*


#### 1.09 AFAC irretratável (sem possibilidade de devolução)

```
// Recebimento
D  Bancos Conta Movimento [AC]  50.000,00
C  Adiantamento para Futuro Aumento de Capital [PL]  50.000,00
// Capitalização
D  Adiantamento para Futuro Aumento de Capital [PL]  50.000,00
C  Capital Social [PL]  50.000,00
```

> Exigir instrumento escrito, irrevogável e com quantidade fixa de quotas.

*🟩 Pesquisado agora · Base: CTG 2000 (CFC); essência sobre a forma*


#### 1.10 AFAC retratável (pode ser devolvido)

```
// Recebimento
D  Bancos Conta Movimento [AC]  50.000,00
C  AFAC - Exigível [PNC]  50.000,00
// Devolução ao sócio
D  AFAC - Exigível [PNC]  50.000,00
C  Bancos Conta Movimento [AC]  50.000,00
```

> Sem documento, o fisco pode tratar como mútuo e cobrar IOF.

*🟩 Pesquisado agora · Base: CPC 39; PN CST 23/1981*


#### 1.11 Ágio na emissão de quotas/ações

```
D  Bancos Conta Movimento [AC]  120.000,00
C  Capital Social [PL]  100.000,00
C  Reserva de Capital - Ágio na Emissão [PL]  20.000,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 182, § 1º, "a"*


#### 1.12 Gastos com emissão de ações

```
D  (-) Gastos com Emissão de Ações [PL]  3.000,00
C  Bancos Conta Movimento [AC]  3.000,00
```

*⬜ Complementado · Base: CPC 08*


### Movimentação de sócios


#### 1.13 Cessão de quotas entre sócios ou para terceiro

```
// Só reclassificação analítica, dentro do PL
D  Capital Social - Sócio A (cedente) [PL]  35.000,00
C  Capital Social - Sócio B (cessionário) [PL]  35.000,00
```

> Preço pago entre as pessoas NÃO passa pela empresa. O ganho de capital é do cedente (PF). Usar o valor nominal, nunca o preço de venda.

*⬜ Complementado · Base: CC art. 1.057*


#### 1.14 Cessão gratuita (doação) de quotas

```
D  Capital Social - Doador [PL]  20.000,00
C  Capital Social - Donatário [PL]  20.000,00
```

> Na empresa é igual à cessão onerosa. ITCMD e eventual ganho de capital são das pessoas físicas.

*🟦 Já ensinado · Base: CC art. 538 e 1.057; em SP, Lei 10.705/2000 (ITCMD)*


#### 1.15 Retirada, exclusão ou falecimento de sócio com pagamento de haveres

```
// Reconhecimento da dívida (balanço de determinação)
D  Capital Social - Sócio Retirante [PL]  30.000,00
D  Lucros Acumulados / Reservas [PL]  45.000,00
C  Haveres de Sócios a Pagar [PC]  75.000,00
// Pagamento
D  Haveres de Sócios a Pagar [PC]  75.000,00
C  Bancos Conta Movimento [AC]  75.000,00
```

> A diferença entre haveres e capital nominal sai do PL, nunca do resultado. Prazo legal: 90 dias da liquidação, salvo contrato (art. 1.031, § 2º).

*🟩 Pesquisado agora · Base: CC art. 1.028 a 1.031; CFC, Perguntas Frequentes "Retirada de sócio"*


#### 1.16 Quotas/ações em tesouraria: aquisição

```
D  (-) Quotas em Tesouraria [PL]  50.000,00
C  Bancos Conta Movimento [AC]  50.000,00
```

> Exige saldo de lucros ou reservas. Não há ganho nem perda no resultado.

*🟩 Pesquisado agora · Base: Orientação do CFC (item 22.16 da NBC TG 1000)*


#### 1.17 Quotas em tesouraria: revenda com lucro

```
D  Bancos Conta Movimento [AC]  58.000,00
C  (-) Quotas em Tesouraria [PL]  50.000,00
C  Reserva de Capital - Resultado em Tesouraria [PL]  8.000,00
```

*🟩 Pesquisado agora · Base: Orientação do CFC; Lei 6.404/1976 art. 182*


#### 1.18 Quotas em tesouraria: cancelamento

```
D  Capital Social [PL]  30.000,00
D  Reservas / Lucros Acumulados [PL]  20.000,00
C  (-) Quotas em Tesouraria [PL]  50.000,00
```

*⬜ Complementado · Base: CC art. 1.082*


#### 1.19 Transformação de EI em LTDA/SLU

```
// Transferência dentro do PL (mesmo CNPJ)
D  Capital do Empresário Individual [PL]  50.000,00
C  Capital Social - Quotas [PL]  50.000,00
```

> O CNPJ e os saldos continuam: não se encerra nem se reabre a escrituração. Só há outro lançamento se o capital mudar no mesmo ato.

*⬜ Complementado · Base: CC art. 968, § 3º, e 1.113 a 1.115*


### Redução de capital


#### 1.20 Redução por perdas irreparáveis

```
D  Capital Social [PL]  40.000,00
C  (-) Prejuízos Acumulados [PL]  40.000,00
```

*⬜ Complementado · Base: CC art. 1.082, I, e 1.083*


#### 1.21 Redução por capital excessivo com devolução ao sócio

```
// Eficácia do ato
D  Capital Social [PL]  60.000,00
C  Capital a Restituir aos Sócios [PC]  60.000,00
// Pagamento
D  Capital a Restituir aos Sócios [PC]  60.000,00
C  Bancos Conta Movimento [AC]  60.000,00
```

> Só tem eficácia após 90 dias da publicação da ata, sem oposição de credor quirografário.

*⬜ Complementado · Base: CC art. 1.082, II, e 1.084; Lei 9.249/1995 art. 22*


#### 1.22 Devolução de capital em bens, por valor contábil

```
D  Capital a Restituir aos Sócios [PC]  60.000,00
D  (-) Depreciação Acumulada [ANC]  40.000,00
C  Imobilizado - Imóveis [ANC]  100.000,00
```

*⬜ Complementado · Base: Lei 9.249/1995 art. 22*


#### 1.23 Redução de capital não integralizado

```
D  Capital Social Subscrito [PL]  25.000,00
C  (-) Capital Social a Integralizar [PL]  25.000,00
```

*⬜ Complementado · Base: CC art. 1.082*


### Resultado, reservas e prejuízos


#### 1.24 Encerramento: receitas

```
D  Receitas (cada conta) [REC]  520.000,00
C  Apuração do Resultado do Exercício [ARE]  520.000,00
```

*🟦 Já ensinado · Base: ITG 2000 (R1); Lei 6.404/1976 art. 187*


#### 1.25 Encerramento: deduções, custos, despesas e tributos sobre o lucro

```
D  Apuração do Resultado do Exercício [ARE]  294.083,00
C  Tributos sobre a Receita [DED]  46.800,00
C  Custos (cada conta) [CUS]  120.000,00
C  Despesas (cada conta) [DES]  53.200,00
C  CSLL e IRPJ [DES]  74.083,00
```

*🟦 Já ensinado · Base: ITG 2000 (R1)*


#### 1.26 Transferência do lucro

```
D  Apuração do Resultado do Exercício [ARE]  225.917,00
C  Lucros Acumulados [PL]  225.917,00
```

> Números do seu curso de Lucro Real (Alfa Ltda., 1T): 520.000 - 294.083 = 225.917.

*🟦 Já ensinado · Base: Lei 6.404/1976 art. 186*


#### 1.27 Transferência do prejuízo

```
D  (-) Prejuízos Acumulados [PL]  35.000,00
C  Apuração do Resultado do Exercício [ARE]  35.000,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 189*


#### 1.28 Absorção de prejuízo com reservas e lucros

```
D  Lucros Acumulados [PL]  10.000,00
D  Reservas de Lucros [PL]  15.000,00
D  Reserva Legal [PL]  10.000,00
C  (-) Prejuízos Acumulados [PL]  35.000,00
```

> Ordem: lucros acumulados, reservas de lucros, reserva legal.

*⬜ Complementado · Base: Lei 6.404/1976 art. 189, parágrafo único*


#### 1.29 Sócios cobrem prejuízo com aporte ou perdão de dívida

```
D  Empréstimos de Sócios [PNC]  35.000,00
C  (-) Prejuízos Acumulados [PL]  35.000,00
```

> Transação de capital entre sócio e empresa. Há risco de a RFB ver receita tributável no perdão de dívida: documentar a deliberação.

*⬜ Complementado · Base: CPC 00; RIR/2018*


#### 1.30 Reserva legal (5% do lucro, até 20% do capital)

```
D  Lucros Acumulados [PL]  11.295,85
C  Reserva Legal [PL]  11.295,85
```

> Obrigatória na S.A.; na LTDA, só se o contrato prever ou adotar regência supletiva da Lei das S.A.

*🟦 Já ensinado · Base: Lei 6.404/1976 art. 193*


#### 1.31 Outras reservas (estatutária, contingências, retenção, lucros a realizar)

```
D  Lucros Acumulados [PL]  50.000,00
C  Reserva de Contingências / Retenção / Estatutária [PL]  50.000,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 194 a 197*


#### 1.32 Reversão de reserva

```
D  Reserva de Contingências [PL]  50.000,00
C  Lucros Acumulados [PL]  50.000,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 195*


#### 1.33 Reserva de incentivos fiscais

```
D  Lucros Acumulados [PL]  20.000,00
C  Reserva de Incentivos Fiscais [PL]  20.000,00
```

> Para subvenções a partir de 2024 vale o regime de crédito fiscal da Lei 14.789/2023 (ver capítulo de operações especiais).

*⬜ Complementado · Base: Lei 6.404/1976 art. 195-A*


#### 1.34 Ajuste de exercícios anteriores: despesa omitida

```
D  Ajustes de Exercícios Anteriores [PL]  8.000,00
C  Fornecedores / Contas a Pagar [PC]  8.000,00
```

> Histórico com motivo, data do fato e lançamento de origem. Só vale para erro ou mudança de política; mudança de estimativa vai prospectivamente ao resultado.

*🟦 Já ensinado · Base: NBC TG 23, itens 42 a 49; Lei 6.404/1976 art. 186, § 1º; ITG 2000 (R1) itens 31 a 36*


#### 1.35 Ajuste de exercícios anteriores: receita ou estoque omitido

```
D  Estoque / Clientes [AC]  12.000,00
C  Ajustes de Exercícios Anteriores [PL]  12.000,00
```

> Verificar ECF retificadora, DCTFWeb e postergação de imposto.

*🟦 Já ensinado · Base: NBC TG 23; CTSC 03/2017*


### Lucros, dividendos e JCP


#### 1.36 Deliberação de distribuição

```
D  Lucros Acumulados [PL]  40.000,00
C  Lucros a Distribuir / Dividendos a Pagar [PC]  40.000,00
```

*🟦 Já ensinado · Base: CC art. 1.007 e 1.071; ICPC 08*


#### 1.37 Pagamento até R$ 50 mil no mês por sócio PF

```
D  Lucros a Distribuir / Dividendos a Pagar [PC]  40.000,00
C  Bancos Conta Movimento [AC]  40.000,00
```

*🟩 Pesquisado agora · Base: Lei 15.270/2025; Perguntas e Respostas RFB*


#### 1.38 Pagamento acima de R$ 50 mil no mês por sócio PF

```
// Pagamento com retenção
D  Lucros a Distribuir / Dividendos a Pagar [PC]  80.000,00
C  IRRF sobre Lucros e Dividendos a Recolher [PC]  8.000,00
C  Bancos Conta Movimento [AC]  72.000,00
// Recolhimento (DARF 1841)
D  IRRF sobre Lucros e Dividendos a Recolher [PC]  8.000,00
C  Bancos Conta Movimento [AC]  8.000,00
```

> Os 10% incidem sobre o TOTAL pago no mês (80.000), não sobre o excedente. Limite por empresa pagadora e por sócio. Vale também no Simples, segundo a RFB. Não residente: 10% sobre qualquer valor.

*🟩 Pesquisado agora · Base: Lei 15.270/2025; Perguntas e Respostas RFB, itens 4, 5, 6 e 11*


#### 1.39 Lucros até 2025 aprovados até 31/12/2025

```
D  Lucros a Distribuir - Apurados até 2025 [PC]  80.000,00
C  Bancos Conta Movimento [AC]  80.000,00
```

> Sem IRRF se pago conforme o cronograma da ata. Mantenha conta separada para provar a origem.

*🟩 Pesquisado agora · Base: Lei 15.270/2025; Perguntas e Respostas RFB, item 8*


#### 1.40 Antecipação de lucros durante o ano

```
// Pagamento
D  Antecipação de Lucros a Sócios (ou redutora do PL) [AC]  10.000,00
C  Bancos Conta Movimento [AC]  10.000,00
// Baixa no encerramento, com lucro suficiente
D  Lucros Acumulados [PL]  10.000,00
C  Antecipação de Lucros a Sócios (ou redutora do PL) [AC]  10.000,00
```

> Exige balancete e previsão contratual. Sem lucro suficiente, o excesso vira crédito contra o sócio ou remuneração tributável.

*🟦 Já ensinado · Base: CC art. 1.059; NBC TG 26*


#### 1.41 Antecipação superior ao lucro apurado

```
D  Créditos com Sócios / Mútuo a Receber [AC]  4.000,00
C  Antecipação de Lucros a Sócios [AC]  4.000,00
```

*⬜ Complementado · Base: CC art. 1.059; Lei 8.212/1991*


#### 1.42 Distribuição desproporcional às quotas

```
D  Lucros Acumulados [PL]  50.000,00
C  Lucros a Distribuir - Sócio A [PC]  35.000,00
C  Lucros a Distribuir - Sócio B [PC]  15.000,00
```

> Só com cláusula contratual e deliberação. Sem isso há risco de requalificação como doação ou remuneração.

*⬜ Complementado · Base: CC art. 1.007*


#### 1.43 Lucros distribuídos em bens

```
D  Lucros a Distribuir / Dividendos a Pagar [PC]  70.000,00
D  (-) Depreciação Acumulada [ANC]  30.000,00
C  Imobilizado [ANC]  100.000,00
```

> Fora da hipótese de devolução de capital, avaliar valor de mercado e distribuição disfarçada de lucros.

*⬜ Complementado · Base: CC art. 1.007; CPC 27*


#### 1.44 JCP: crédito aos sócios

```
// Crédito
D  Lucros Acumulados - JCP (ou Despesa Financeira - JCP) [PL]  50.000,00
C  IRRF sobre JCP a Recolher [PC]  8.750,00
C  JCP a Pagar [PC]  41.250,00
// Pagamento
D  JCP a Pagar [PC]  41.250,00
C  Bancos Conta Movimento [AC]  41.250,00
```

> IRRF de 17,5% desde 2026 (era 15%). Societariamente é destinação do lucro (ICPC 08); se passar pela despesa para fins fiscais, reverter na DRE. Dedutível no IRPJ e na CSLL, dentro dos limites do art. 9º.

*🟩 Pesquisado agora · Base: Lei 9.249/1995 art. 9º; LC 224/2025*


#### 1.45 JCP recebido por PJ

```
D  Bancos Conta Movimento [AC]  8.250,00
D  IRRF a Compensar [AC]  1.750,00
C  Receita de Juros sobre Capital Próprio [REC]  10.000,00
```

*⬜ Complementado · Base: Lei 9.249/1995 art. 9º*


#### 1.46 Dividendos recebidos: investimento ao custo

```
D  Bancos Conta Movimento [AC]  10.000,00
C  Receita de Dividendos [REC]  10.000,00
```

*⬜ Complementado · Base: CPC 48; Lei 9.249/1995 art. 10*


### Relações financeiras com sócios


#### 1.47 Empréstimo do sócio para a empresa

```
// Entrada
D  Bancos Conta Movimento [AC]  20.000,00
C  Empréstimos de Sócios [PNC]  20.000,00
// Juros contratados
D  Juros sobre Empréstimos de Sócios [DES]  200,00
C  Empréstimos de Sócios [PNC]  200,00
// Devolução parcial
D  Empréstimos de Sócios [PNC]  5.000,00
C  Bancos Conta Movimento [AC]  5.000,00
```

> Contrato escrito e capacidade financeira do sócio na DIRPF. Sem prova, risco de omissão de receita.

*🟦 Já ensinado · Base: CC art. 586; CPC 48*


#### 1.48 Empréstimo da empresa ao sócio (mútuo ativo)

```
// Liberação, IOF hipotético
D  Mútuo a Receber - Sócios [ANC]  30.000,00
C  Bancos Conta Movimento [AC]  29.500,00
C  IOF a Recolher [PC]  500,00
// Juros mensais
D  Mútuo a Receber - Sócios [ANC]  300,00
C  Receita de Juros de Mútuo [REC]  300,00
```

> Saldo recorrente sem devolução costuma ser requalificado como pró-labore ou lucro disfarçado.

*⬜ Complementado · Base: Decreto 6.306/2007; Lei 9.779/1999 art. 13*


#### 1.49 Despesa particular do sócio paga pela empresa

```
D  Adiantamentos a Sócios (a reembolsar) [AC]  1.800,00
C  Bancos Conta Movimento [AC]  1.800,00
```

> Nunca em despesa. Regularizar por reembolso, desconto de pró-labore ou distribuição formal.

*⬜ Complementado · Base: Princípio da entidade; Lei 6.404/1976*


### Reorganizações e encerramento


#### 1.50 Incorporação: baixa na incorporada

```
// Transferência dos ativos
D  Conta de Incorporação [TRANS]  500.000,00
C  Ativos (cada conta) [AC/ANC]  500.000,00
// Transferência dos passivos
D  Passivos (cada conta) [PC/PNC]  200.000,00
C  Conta de Incorporação [TRANS]  200.000,00
// Baixa do PL
D  Capital, Reservas e Lucros [PL]  300.000,00
C  Conta de Incorporação [TRANS]  300.000,00
```

> A conta de incorporação zera. Obrigações acessórias (ECD, ECF) têm prazo próprio do evento.

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 226 e 227; CC art. 1.116 a 1.118*


#### 1.51 Incorporação: entrada na incorporadora, sem participação prévia

```
D  Ativos (cada conta) [AC/ANC]  500.000,00
C  Passivos (cada conta) [PC/PNC]  200.000,00
C  Capital Social (aumento) [PL]  300.000,00
```

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 227*


#### 1.52 Incorporação de controlada integral

```
D  Ativos (cada conta) [AC/ANC]  500.000,00
C  Passivos (cada conta) [PC/PNC]  200.000,00
C  Investimentos em Controladas [ANC]  300.000,00
```

> Investimento é eliminado, sem aumento de capital. Mais-valia e goodwill: Lei 12.973/2014.

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 226, § 1º*


#### 1.53 Fusão

```
// Na nova sociedade
D  Ativos de A e B [AC/ANC]  900.000,00
C  Passivos de A e B [PC/PNC]  350.000,00
C  Capital Social [PL]  550.000,00
```

> Em A e B, a baixa é igual à da incorporada.

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 228; CC art. 1.119*


#### 1.54 Cisão parcial: na cindida

```
// Saída dos ativos
D  Conta de Cisão [TRANS]  200.000,00
C  Ativos Cindidos [AC/ANC]  200.000,00
// Saída dos passivos
D  Passivos Cindidos [PC/PNC]  80.000,00
C  Conta de Cisão [TRANS]  80.000,00
// Redução do PL
D  Capital e Reservas (proporcional) [PL]  120.000,00
C  Conta de Cisão [TRANS]  120.000,00
```

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 229*


#### 1.55 Cisão: na sociedade que recebe

```
D  Ativos Recebidos [AC/ANC]  200.000,00
C  Passivos Recebidos [PC/PNC]  80.000,00
C  Capital Social [PL]  120.000,00
```

> Prejuízo fiscal: a sucessora não compensa o da sucedida; na cisão parcial, a cindida mantém só a parte proporcional ao PL remanescente.

*🟩 Pesquisado agora · Base: Lei 6.404/1976 art. 229*


#### 1.56 Dissolução: realização e pagamento

```
// Venda do ativo com perda
D  Bancos Conta Movimento [AC]  45.000,00
D  Resultado da Liquidação - Perdas [DES]  5.000,00
C  Estoques / Imobilizado líquido [AC/ANC]  50.000,00
// Quitação dos passivos
D  Passivos (cada conta) [PC/PNC]  20.000,00
C  Bancos Conta Movimento [AC]  20.000,00
```

*🟩 Pesquisado agora · Base: CC art. 1.102 a 1.112*


#### 1.57 Extinção: partilha do acervo e zeramento do PL

```
// Apuração do valor a restituir
D  Capital Social [PL]  30.000,00
D  Lucros Acumulados [PL]  10.000,00
C  Acervo Líquido a Restituir aos Sócios [PC]  40.000,00
// Entrega
D  Acervo Líquido a Restituir aos Sócios [PC]  40.000,00
C  Bancos Conta Movimento [AC]  40.000,00
```

> Separe devolução de capital de distribuição de lucro: a segunda segue a Lei 15.270/2025.

*🟩 Pesquisado agora · Base: CC art. 1.108; Lei 9.249/1995 art. 22*


#### 1.58 Extinção com dívidas assumidas pelos sócios

```
// Assunção do passivo
D  Tributos e Parcelamentos a Pagar [PC/PNC]  12.000,00
C  Aporte dos Sócios - Assunção de Dívidas [PL]  12.000,00
// Zeramento
D  Aporte dos Sócios - Assunção de Dívidas [PL]  12.000,00
D  Capital Social [PL]  10.000,00
C  (-) Prejuízos Acumulados [PL]  22.000,00
```

> O balanço final tem que ficar zerado. A baixa no CNPJ não extingue a dívida; os sócios respondem.

*🟩 Pesquisado agora · Base: CC art. 1.110; LC 123/2006 art. 9º*


---

## 2. Comércio


### Compras de mercadorias


#### 2.01 Compra para revenda: Simples Nacional (CFOP 1.102/2.102)

```
D  Estoque de Mercadorias [AC]  10.000,00
C  Fornecedores [PC]  10.000,00
```

> Sem crédito: tributos compõem o custo.

*🟦 Já ensinado · Base: NBC TG 16 item 11; LC 123/2006 art. 23*


#### 2.02 Compra para revenda: Lucro Presumido

```
D  Estoque de Mercadorias [AC]  8.200,00
D  ICMS a Recuperar [AC]  1.800,00
C  Fornecedores [PC]  10.000,00
```

> IPI, se houver e a empresa não for contribuinte, soma ao custo.

*🟦 Já ensinado · Base: LC 87/1996 art. 20; Lei 9.718/1998*


#### 2.03 Compra para revenda: Lucro Real

```
D  Estoque de Mercadorias [AC]  7.441,50
D  ICMS a Recuperar [AC]  1.800,00
D  PIS a Recuperar [AC]  135,30
D  COFINS a Recuperar [AC]  623,20
C  Fornecedores [PC]  10.000,00
```

> ✏️ Base do crédito de PIS/COFINS SEM o ICMS: (10.000 - 1.800) x 1,65% e 7,6%. O guia de CFOP anterior usava o valor cheio.

*🟩 Pesquisado agora · Base: Leis 10.637/2002 e 10.833/2003 art. 3º, com a Lei 14.592/2023; STJ Tema 1364*


#### 2.04 Compra com ICMS-ST: Simples e Presumido (1.403/2.403)

```
D  Estoque de Mercadorias [AC]  10.900,00
C  Fornecedores [PC]  10.900,00
```

> Produtos 10.000 + ST 900.

*🟦 Já ensinado · Base: LC 87/1996 art. 6º a 10; NBC TG 16*


#### 2.05 Compra com ICMS-ST: Lucro Real

```
D  Estoque de Mercadorias [AC]  10.141,50
D  PIS a Recuperar [AC]  135,30
D  COFINS a Recuperar [AC]  623,20
C  Fornecedores [PC]  10.900,00
```

> O ICMS-ST fica no custo contábil, mas não gera crédito de PIS/COFINS.

*🟩 Pesquisado agora · Base: STJ Temas 1231 e 1364; IN RFB 2.121/2022 art. 170*


#### 2.06 Compra de produto monofásico ou alíquota zero

```
D  Estoque de Mercadorias [AC]  8.200,00
D  ICMS a Recuperar [AC]  1.800,00
C  Fornecedores [PC]  10.000,00
```

> Sem crédito de PIS/COFINS para o revendedor.

*⬜ Complementado · Base: Lei 10.147/2000; Lei 10.485/2002; STJ Tema 1093*


#### 2.07 Pagamento ao fornecedor com desconto financeiro

```
D  Fornecedores [PC]  10.000,00
C  Bancos Conta Movimento [AC]  9.800,00
C  Descontos Obtidos (financeiro) [REC]  200,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 187*


#### 2.08 Pagamento ao fornecedor com juros e multa

```
D  Fornecedores [PC]  10.000,00
D  Juros Passivos [DES]  100,00
D  Multas Contratuais [DES]  200,00
C  Bancos Conta Movimento [AC]  10.300,00
```

*⬜ Complementado · Base: RIR/2018*


#### 2.09 Desconto incondicional ou bonificação na nota de compra

```
D  Estoque de Mercadorias (já líquido) [AC]  9.500,00
C  Fornecedores [PC]  9.500,00
```

*⬜ Complementado · Base: NBC TG 16 item 11*


#### 2.10 Mercadoria recebida em bonificação, sem cobrança

```
D  Estoque de Mercadorias - Item X (custo rateado) [AC]  100,00
C  Estoque de Mercadorias - Item X (lote comprado) [AC]  100,00
```

> Vinculada à compra: não é receita, só dilui o custo unitário (ajuste de quantidade). Desvinculada: há controvérsia tributária; a RFB já tratou como receita.

*⬜ Complementado · Base: NBC TG 16*


#### 2.11 Rebate / verba de fornecedor

```
D  Fornecedores [PC]  500,00
C  Estoque de Mercadorias (ou CMV, se já vendido) [AC]  500,00
```

> Se for pagamento por serviço distinto (ponta de gôndola, propaganda), é receita de serviço.

*⬜ Complementado · Base: NBC TG 16 item 11; CPC 47*


#### 2.12 Frete sobre compras: Lucro Real

```
D  Estoque de Mercadorias [AC]  798,60
D  ICMS a Recuperar [AC]  120,00
D  PIS a Recuperar [AC]  14,52
D  COFINS a Recuperar [AC]  66,88
C  Fretes a Pagar [PC]  1.000,00
```

> No Simples, 1.000 no estoque. No Presumido, só o ICMS sai do custo.

*⬜ Complementado · Base: NBC TG 16 item 11; Lei 10.833/2003 art. 3º*


#### 2.13 Devolução de compra: Lucro Real (5.202/6.202)

```
D  Fornecedores [PC]  1.000,00
C  Estoque de Mercadorias [AC]  744,15
C  ICMS a Recuperar / a Recolher [AC]  180,00
C  PIS a Recuperar [AC]  13,53
C  COFINS a Recuperar [AC]  62,32
```

> No Simples: D Fornecedores / C Estoque pelo total.

*⬜ Complementado · Base: Convênio s/nº de 1970; Leis 10.637 e 10.833*


#### 2.14 Mercadorias em trânsito

```
// Embarque com controle já transferido (FOB)
D  Mercadorias em Trânsito [AC]  8.000,00
C  Fornecedores [PC]  8.000,00
// Chegada
D  Estoque de Mercadorias [AC]  8.000,00
C  Mercadorias em Trânsito [AC]  8.000,00
```

*⬜ Complementado · Base: CPC 16; CPC 47 (transferência de controle)*


#### 2.15 Compra para entrega futura

```
// Nota de simples faturamento, com pagamento
D  Adiantamento a Fornecedores [AC]  10.000,00
C  Bancos Conta Movimento [AC]  10.000,00
// Nota de remessa (5.117), na entrega
D  Estoque de Mercadorias [AC]  10.000,00
C  Adiantamento a Fornecedores [AC]  10.000,00
```

> Lançar as duas notas contra Fornecedores duplica o passivo (caso já visto nas suas notas de clínica).

*⬜ Complementado · Base: CPC 47; Convênio s/nº de 1970*


### Vendas de mercadorias


#### 2.16 Venda a prazo

```
D  Clientes / Duplicatas a Receber [AC]  10.000,00
C  Receita Bruta de Vendas [REC]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 2.17 Venda à vista (dinheiro ou Pix)

```
D  Caixa / Bancos Conta Movimento [AC]  10.000,00
C  Receita Bruta de Vendas [REC]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 2.18 Tributos sobre a venda: Lucro Presumido

```
D  ICMS sobre Vendas [DED]  1.800,00
D  PIS sobre Faturamento [DED]  53,30
D  COFINS sobre Faturamento [DED]  246,00
C  ICMS a Recolher [PC]  1.800,00
C  PIS a Recolher [PC]  53,30
C  COFINS a Recolher [PC]  246,00
```

> Base de PIS/COFINS sem o ICMS destacado (8.200 x 0,65% e 3%).

*⬜ Complementado · Base: Lei 9.718/1998; RE 574.706*


#### 2.19 Tributos sobre a venda: Lucro Real

```
D  ICMS sobre Vendas [DED]  1.800,00
D  PIS sobre Faturamento [DED]  135,30
D  COFINS sobre Faturamento [DED]  623,20
C  ICMS a Recolher [PC]  1.800,00
C  PIS a Recolher [PC]  135,30
C  COFINS a Recolher [PC]  623,20
```

*⬜ Complementado · Base: Leis 10.637/2002 e 10.833/2003; RE 574.706*


#### 2.20 Simples Nacional sobre a venda

```
D  (-) Simples Nacional [DED]  730,00
C  Simples Nacional a Recolher [PC]  730,00
```

> É dedução da receita, por competência, não despesa tributária no pagamento.

*🟩 Pesquisado agora · Base: OT CFC 04/2026 (dedução da receita bruta)*


#### 2.21 CMV: inventário permanente

```
D  Custo das Mercadorias Vendidas [CUS]  6.000,00
C  Estoque de Mercadorias [AC]  6.000,00
```

*🟦 Já ensinado · Base: NBC TG 16 item 34*


#### 2.22 CMV: inventário periódico

```
// Durante o mês, compra direto no estoque; no fechamento, baixa a diferença (50.000 + 30.000 - 45.000)
D  Custo das Mercadorias Vendidas [CUS]  35.000,00
C  Estoque de Mercadorias [AC]  35.000,00
```

> Sem inventário final confiável o CMV fica errado: foi o achado R5 da auditoria registrada na sua skill.

*🟦 Já ensinado · Base: CMV = estoque inicial + compras - estoque final*


#### 2.23 Venda como substituto tributário (indústria/importador)

```
D  Clientes [AC]  11.200,00
C  Receita Bruta de Vendas [REC]  10.000,00
C  ICMS-ST a Recolher [PC]  1.200,00
```

> O ST é cobrado do cliente e não é receita. O ICMS próprio vai em dedução.

*⬜ Complementado · Base: LC 87/1996*


#### 2.24 DIFAL a consumidor final de outro estado

```
D  ICMS DIFAL sobre Vendas [DED]  600,00
C  ICMS DIFAL a Recolher [PC]  600,00
```

*⬜ Complementado · Base: EC 87/2015; LC 190/2022*


#### 2.25 Devolução de venda (1.202/2.202): Lucro Real

```
// Receita e tributos
D  Devoluções de Vendas [DED]  1.000,00
C  Clientes (ou Bancos / Créditos de Clientes) [AC]  1.000,00
D  ICMS a Recolher [PC]  180,00
D  PIS a Recolher [PC]  13,53
D  COFINS a Recolher [PC]  62,32
C  ICMS sobre Vendas [DED]  180,00
C  PIS sobre Faturamento [DED]  13,53
C  COFINS sobre Faturamento [DED]  62,32
// Custo
D  Estoque de Mercadorias [AC]  600,00
C  Custo das Mercadorias Vendidas [CUS]  600,00
```

> Se voltar avariada: D Perdas com Estoque em vez de Estoque. No Simples, estorna-se D Simples a Recolher / C (-) Simples Nacional.

*⬜ Complementado · Base: CPC 47*


#### 2.26 Desconto incondicional e abatimento sobre venda

```
D  Descontos Incondicionais / Abatimentos [DED]  300,00
C  Clientes [AC]  300,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 187*


#### 2.27 Desconto financeiro concedido

```
D  Bancos Conta Movimento [AC]  9.800,00
D  Descontos Financeiros Concedidos [DES]  200,00
C  Clientes [AC]  10.000,00
```

> Pelas normas completas, desconto previsível reduz a receita desde a venda.

*⬜ Complementado · Base: CPC 47 (contraprestação variável)*


#### 2.28 Recebimento com juros por atraso

```
D  Bancos Conta Movimento [AC]  10.150,00
C  Clientes [AC]  10.000,00
C  Juros Ativos / Multas Recebidas [REC]  150,00
```

*⬜ Complementado · Base: CPC 47 / CPC 48*


#### 2.29 Venda para entrega futura com recebimento antecipado

```
// Recebimento
D  Bancos Conta Movimento [AC]  10.000,00
C  Adiantamento de Clientes / Passivo de Contrato [PC]  10.000,00
// Entrega
D  Adiantamento de Clientes / Passivo de Contrato [PC]  10.000,00
C  Receita Bruta de Vendas [REC]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 2.30 Vale-presente e programa de fidelidade

```
// Venda com pontos
D  Bancos Conta Movimento [AC]  1.000,00
C  Receita Bruta de Vendas [REC]  950,00
C  Passivo de Contrato - Fidelidade [PC]  50,00
// Resgate ou expiração
D  Passivo de Contrato - Fidelidade [PC]  50,00
C  Receita Bruta de Vendas [REC]  50,00
```

*⬜ Complementado · Base: CPC 47*


#### 2.31 Venda com direito de devolução

```
// Venda (devolução estimada de 5%)
D  Clientes [AC]  10.000,00
C  Receita Bruta de Vendas [REC]  9.500,00
C  Passivo de Restituição [PC]  500,00
// Custo
D  Custo das Mercadorias Vendidas [CUS]  5.700,00
D  Ativo de Direito de Devolução [AC]  300,00
C  Estoque de Mercadorias [AC]  6.000,00
```

*⬜ Complementado · Base: CPC 47 itens B20 a B27*


#### 2.32 Exportação

```
// Venda na taxa do dia
D  Clientes no Exterior [AC]  50.000,00
C  Receita de Exportação [REC]  50.000,00
// Recebimento com variação cambial positiva
D  Bancos Conta Movimento [AC]  51.000,00
C  Clientes no Exterior [AC]  50.000,00
C  Variação Cambial Ativa [REC]  1.000,00
```

*⬜ Complementado · Base: CF art. 155, § 2º, X; CPC 02*


#### 2.33 Comissão sobre vendas

```
D  Comissões sobre Vendas [DES]  500,00
C  Comissões a Pagar [PC]  500,00
```

*⬜ Complementado · Base: CPC 47 (custo para obter contrato)*


#### 2.34 Frete sobre vendas

```
D  Fretes sobre Vendas [DES]  400,00
C  Fretes a Pagar [PC]  400,00
```

> Lucro Real: crédito de PIS/COFINS quando o ônus é do vendedor (Lei 10.833, art. 3º, IX).

*⬜ Complementado · Base: Lei 6.404/1976 art. 187*


### Cartões, marketplace e delivery


#### 2.35 Venda no cartão

```
D  Cartões a Receber (débito / crédito à vista / parcelado) [AC]  1.000,00
C  Receita Bruta de Vendas [REC]  1.000,00
```

*🟦 Já ensinado · Base: CPC 47; CPC 48*


#### 2.36 Repasse da adquirente com taxa (MDR)

```
D  Bancos Conta Movimento [AC]  970,00
D  Taxa de Administração de Cartões [DES]  30,00
C  Cartões a Receber [AC]  1.000,00
```

> A receita é o valor bruto. Lançar só o líquido omite receita.

*🟦 Já ensinado · Base: Regra R21 do seu documento de recebíveis*


#### 2.37 Antecipação de recebíveis de cartão

```
D  Bancos Conta Movimento [AC]  930,00
D  Taxa de Administração de Cartões [DES]  30,00
D  Despesa Financeira - Antecipação [DES]  40,00
C  Cartões a Receber [AC]  1.000,00
```

*⬜ Complementado · Base: CPC 48*


#### 2.38 Aluguel de maquininha descontado do repasse

```
// Competência
D  Aluguel de Equipamentos [DES]  100,00
C  Fornecedores - Adquirente [PC]  100,00
// Repasse líquido
D  Bancos Conta Movimento [AC]  870,00
D  Taxa de Administração de Cartões [DES]  30,00
D  Fornecedores - Adquirente [PC]  100,00
C  Cartões a Receber [AC]  1.000,00
```

> Não pagar de novo o título do contas a pagar: é o mesmo desconto.

*🟦 Já ensinado · Base: Regra R22*


#### 2.39 Cancelamento de venda / chargeback

```
// Estorno da venda
D  Vendas Canceladas [DED]  1.000,00
C  Cartões a Receber [AC]  1.000,00
// Estorno da taxa, se devolvida
D  Cartões a Receber [AC]  30,00
C  Taxa de Administração de Cartões [DES]  30,00
```

*🟦 Já ensinado · Base: Regra R23*


#### 2.40 Venda por marketplace

```
// Venda
D  Marketplace a Receber [AC]  1.000,00
C  Receita Bruta de Vendas [REC]  1.000,00
// Repasse
D  Bancos Conta Movimento [AC]  820,00
D  Comissão de Marketplace [DES]  150,00
D  Tarifa de Frete / Logística [DES]  30,00
C  Marketplace a Receber [AC]  1.000,00
```

*⬜ Complementado · Base: CPC 47 (vendedor é principal)*


#### 2.41 Dropshipping: atuando como agente

```
// Venda ao consumidor
D  Bancos Conta Movimento [AC]  1.000,00
C  Receita de Intermediação [REC]  200,00
C  Repasse a Fornecedor [PC]  800,00
```

> Se a empresa controla a mercadoria antes de entregar, é principal: receita de 1.000 e custo de 800.

*⬜ Complementado · Base: CPC 47 itens B34 a B38*


### Remessas e operações sem venda


#### 2.42 Consignação: consignante

```
// Remessa (5.917)
D  Mercadorias em Consignação com Terceiros [AC]  6.000,00
C  Estoque de Mercadorias [AC]  6.000,00
// Venda pelo consignatário
D  Clientes [AC]  10.000,00
C  Receita Bruta de Vendas [REC]  10.000,00
D  Custo das Mercadorias Vendidas [CUS]  6.000,00
C  Mercadorias em Consignação com Terceiros [AC]  6.000,00
```

*⬜ Complementado · Base: CPC 47 item B77*


#### 2.43 Consignação: consignatário

```
// Recebimento (controle)
D  Mercadorias de Terceiros em Consignação [COMP]  10.000,00
C  Consignantes - Mercadorias Recebidas [COMP]  10.000,00
// Venda ao cliente por 12.000, compra simbólica por 10.000
D  Clientes [AC]  12.000,00
C  Receita Bruta de Vendas [REC]  12.000,00
D  Custo das Mercadorias Vendidas [CUS]  10.000,00
C  Fornecedores - Consignação [PC]  10.000,00
// Baixa do controle
D  Consignantes - Mercadorias Recebidas [COMP]  10.000,00
C  Mercadorias de Terceiros em Consignação [COMP]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 2.44 Remessa para armazém geral ou depósito (5.905)

```
D  Mercadorias em Armazém Geral [AC]  5.000,00
C  Estoque de Mercadorias [AC]  5.000,00
```

> Retorno: inverter. Taxa de armazenagem: despesa do período.

*🟦 Já ensinado · Base: NBC TG 16*


#### 2.45 Remessa para venda fora do estabelecimento (5.904)

```
D  Mercadorias em Poder de Representantes [AC]  5.000,00
C  Estoque de Mercadorias [AC]  5.000,00
```

*🟦 Já ensinado · Base: CPC 47*


#### 2.46 Remessa em demonstração (5.912) ou simples remessa (5.949)

```
D  Mercadorias em Poder de Terceiros [AC]  2.000,00
C  Estoque de Mercadorias [AC]  2.000,00
```

> Se a nota destacar ICMS: D ICMS a Recuperar (transitório) / C ICMS a Recolher, revertendo no retorno.

*🟦 Já ensinado · Base: CPC 47*


#### 2.47 Remessa de bem para conserto (5.915; retorno 1.916)

```
// Remessa
D  Imobilizado em Poder de Terceiros [ANC]  10.000,00
C  Imobilizado [ANC]  10.000,00
// Conserto rotineiro
D  Manutenção e Reparos [DES]  800,00
C  Fornecedores [PC]  800,00
```

> A depreciação continua. Se o reparo aumentar vida útil ou capacidade, D Imobilizado. O CFOP 5.924 citado antes não é de conserto.

*🟦 Já ensinado · Base: CPC 27 itens 12 a 14*


#### 2.48 Transferência entre matriz e filial (5.152/1.152)

```
D  Estoque - Filial [AC]  5.000,00
C  Estoque - Matriz [AC]  5.000,00
```

> Sem receita. O crédito de ICMS pode ser transferido conforme LC 204/2023 e a norma estadual.

*⬜ Complementado · Base: ADC 49 STF; LC 204/2023*


#### 2.49 Amostra grátis

```
D  Amostras Grátis (despesa com vendas) [DES]  300,00
C  Estoque de Mercadorias [AC]  300,00
```

*⬜ Complementado · Base: RICMS estadual*


#### 2.50 Brindes: compra e distribuição

```
// Compra
D  Estoque de Brindes [AC]  1.000,00
C  Fornecedores [PC]  1.000,00
// Distribuição
D  Brindes (adição no LALUR) [DES]  1.000,00
C  Estoque de Brindes [AC]  1.000,00
```

> Indedutível no Lucro Real, IRPJ e CSLL. ICMS na saída conforme RICMS: D Despesa / C ICMS a Recolher.

*⬜ Complementado · Base: Lei 9.249/1995 art. 13, VII*


#### 2.51 Doação de mercadorias

```
D  Doações [DES]  700,00
C  Estoque de Mercadorias [AC]  700,00
```

> Não passa pelo custo. Dedutível só nas hipóteses legais (entidade civil, OSCIP, ensino e pesquisa) e limites.

*🟦 Já ensinado · Base: Regra R7 da sua skill; Lei 9.249/1995 art. 13, § 2º*


#### 2.52 Troca / permuta de mercadorias

```
// Itens de natureza e valor diferentes
D  Estoque de Mercadorias (recebidas) [AC]  5.000,00
C  Receita Bruta de Vendas (permuta) [REC]  5.000,00
D  Custo das Mercadorias Vendidas [CUS]  3.500,00
C  Estoque de Mercadorias (entregues) [AC]  3.500,00
```

> Permuta de itens iguais entre empresas do mesmo ramo para facilitar venda a clientes não gera receita.

*⬜ Complementado · Base: CPC 47 item 5(d)*


#### 2.53 Mercadoria retirada para uso próprio

```
D  Material de Consumo (ou Imobilizado) [DES]  400,00
C  Estoque de Mercadorias [AC]  400,00
```

*⬜ Complementado · Base: NBC TG 16; RICMS*


### Ajustes de estoque


#### 2.54 Quebra, furto ou perda normal

```
D  Perdas e Quebras de Estoque [CUS]  500,00
C  Estoque de Mercadorias [AC]  500,00
```

> Estornar créditos: D Perdas / C ICMS, PIS e COFINS a Recuperar, conforme a lei.

*⬜ Complementado · Base: NBC TG 16 item 34; RIR/2018*


#### 2.55 Produto vencido ou inutilizado

```
D  Perdas com Produtos Vencidos [DES]  500,00
C  Estoque [AC]  500,00
```

> Lucro Real: sem laudo ou certificado de destruição, adicionar no LALUR.

*🟦 Já ensinado · Base: NBC TG 16 itens 28 a 34; RIR/2018*


#### 2.56 Sobra de inventário

```
D  Estoque de Mercadorias [AC]  300,00
C  Ajuste de Inventário (redução do CMV) [CUS]  300,00
```

> Sobra relevante costuma indicar compra sem nota ou erro de baixa: investigar antes.

*⬜ Complementado · Base: NBC TG 16; NBC TG 23*


#### 2.57 Ajuste ao valor realizável líquido

```
// Perda estimada
D  Perda Estimada em Estoques [CUS]  1.500,00
C  (-) Perda Estimada em Estoques [AC]  1.500,00
// Reversão
D  (-) Perda Estimada em Estoques [AC]  400,00
C  Reversão de Perda Estimada em Estoques [CUS]  400,00
```

> A perda estimada é adicionada no LALUR até a realização.

*⬜ Complementado · Base: NBC TG 16 itens 28 a 33*


### Apuração de ICMS


#### 2.58 Encontro de contas, imposto a pagar

```
// Compensação
D  ICMS a Recolher [PC]  3.000,00
C  ICMS a Recuperar [AC]  3.000,00
// Pagamento do saldo
D  ICMS a Recolher [PC]  1.200,00
C  Bancos Conta Movimento [AC]  1.200,00
```

> Saldo credor: permanece em ICMS a Recuperar.

*⬜ Complementado · Base: LC 87/1996 art. 24*


#### 2.59 Antecipação tributária na entrada

```
// Sem encerramento da tributação
D  ICMS Antecipado a Recuperar [AC]  350,00
C  ICMS Antecipação a Recolher [PC]  350,00
```

> Com encerramento da tributação, ou no Simples: D Estoque.

*⬜ Complementado · Base: RICMS estadual*


#### 2.60 DIFAL na compra para uso/consumo ou imobilizado

```
D  Material de Consumo (ou Imobilizado) [DES]  120,00
C  ICMS DIFAL a Recolher [PC]  120,00
```

*⬜ Complementado · Base: CF art. 155, § 2º, VII; LC 190/2022*


---

## 3. Serviços


### Receita de serviços


#### 3.01 Emissão de NFS-e ou prestação concluída

```
D  Clientes [AC]  10.000,00
C  Receita de Prestação de Serviços [REC]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 3.02 Tributos sobre serviços: Lucro Presumido

```
D  ISS sobre Serviços [DED]  500,00
D  PIS sobre Faturamento [DED]  65,00
D  COFINS sobre Faturamento [DED]  300,00
C  ISS a Recolher [PC]  500,00
C  PIS a Recolher [PC]  65,00
C  COFINS a Recolher [PC]  300,00
```

> ISS de 5% ilustrativo. Lucro Real: PIS 165 e COFINS 760, salvo atividades mantidas no cumulativo. Simples: um único lançamento em (-) Simples Nacional. A exclusão do ISS da base (STF Tema 118) deve ser conferida.

*⬜ Complementado · Base: LC 116/2003; Lei 9.718/1998*


#### 3.03 Serviço prestado e ainda não faturado

```
// Fechamento do mês
D  Serviços a Faturar / Ativo de Contrato [AC]  8.000,00
C  Receita de Prestação de Serviços [REC]  8.000,00
// Emissão da nota no mês seguinte
D  Clientes [AC]  8.000,00
C  Serviços a Faturar / Ativo de Contrato [AC]  8.000,00
```

> Competência é da prestação, não da nota.

*🟦 Já ensinado · Base: CPC 47; regra R1 da sua skill*


#### 3.04 Mensalidade ou anuidade recebida antecipadamente

```
// Recebimento anual
D  Bancos Conta Movimento [AC]  12.000,00
C  Receita Diferida / Passivo de Contrato [PC]  12.000,00
// Apropriação mensal
D  Receita Diferida / Passivo de Contrato [PC]  1.000,00
C  Receita de Prestação de Serviços [REC]  1.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 3.05 Adiantamento de cliente

```
// Recebimento sem serviço prestado
D  Bancos Conta Movimento [AC]  3.000,00
C  Adiantamento de Clientes [PC]  3.000,00
// Prestado o serviço e emitida a nota (D Clientes / C Receita), compensar
D  Adiantamento de Clientes [PC]  3.000,00
C  Clientes [AC]  3.000,00
```

> Se o serviço já foi prestado, não é adiantamento: é receita da competência.

*🟦 Já ensinado · Base: CPC 47; regra R2 da sua skill*


#### 3.06 Recebimento com retenções federais e ISS

```
D  Bancos Conta Movimento [AC]  8.885,00
D  IRRF a Compensar [AC]  150,00
D  CSLL Retida a Compensar [AC]  100,00
D  COFINS Retida a Compensar [AC]  300,00
D  PIS Retido a Compensar [AC]  65,00
D  ISS a Recolher (retido pelo tomador) [PC]  500,00
C  Clientes [AC]  10.000,00
```

> IRRF 1,5%; CSRF 4,65%. Prestador do Simples não sofre IRRF nem CSRF; ISS retido depende do município.

*🟦 Já ensinado · Base: IN SRF 459/2004; Lei 10.833/2003 art. 30; LC 116/2003*


#### 3.07 Compensação das retenções no fechamento

```
D  PIS a Recolher [PC]  65,00
D  COFINS a Recolher [PC]  300,00
D  CSLL a Recolher [PC]  100,00
D  IRPJ a Recolher [PC]  150,00
C  PIS Retido a Compensar [AC]  65,00
C  COFINS Retida a Compensar [AC]  300,00
C  CSLL Retida a Compensar [AC]  100,00
C  IRRF a Compensar [AC]  150,00
```

*⬜ Complementado · Base: Lei 10.833/2003 art. 36*


#### 3.08 INSS de 11% retido: prestador

```
// Recebimento
D  Bancos Conta Movimento [AC]  8.900,00
D  INSS Retido a Compensar [AC]  1.100,00
C  Clientes [AC]  10.000,00
// Compensação na DCTFWeb
D  INSS a Recolher [PC]  1.100,00
C  INSS Retido a Compensar [AC]  1.100,00
```

*⬜ Complementado · Base: Lei 8.212/1991 art. 31*


#### 3.09 ISS fixo (sociedade uniprofissional)

```
D  ISS Fixo sobre Serviços [DED]  450,00
C  ISS a Recolher [PC]  450,00
```

*🟦 Já ensinado · Base: DL 406/1968 art. 9º; lei municipal*


#### 3.10 Cancelamento de NFS-e

```
D  Serviços Cancelados [DED]  1.000,00
C  Clientes [AC]  1.000,00
```

> Estornar também os tributos.

*⬜ Complementado · Base: CPC 47; NBC TG 23 se de exercício anterior*


### Custos e contratos de serviço


#### 3.11 Custo do serviço prestado: materiais

```
// Compra (CFOP 1.128/2.128, ISS; 1.126/2.126, ICMS)
D  Estoque de Materiais para Serviços [AC]  2.000,00
C  Fornecedores [PC]  2.000,00
// Aplicação
D  Custo dos Serviços Prestados - Materiais [CUS]  2.000,00
C  Estoque de Materiais para Serviços [AC]  2.000,00
```

> O guia anterior indicava 1.152, que é transferência para comercialização.

*🟦 Já ensinado · Base: NBC TG 16; REsp 1.221.170*


#### 3.12 Custo do serviço prestado: pessoal

```
D  Custo dos Serviços Prestados - Pessoal [CUS]  5.000,00
C  Salários e Encargos a Pagar [PC]  5.000,00
```

*⬜ Complementado · Base: CPC 47 item 95*


#### 3.13 Subcontratação

```
D  Serviços de Terceiros - Subcontratados [CUS]  3.000,00
C  Fornecedores [PC]  3.000,00
```

*⬜ Complementado · Base: CPC 47*


#### 3.14 Reembolso de despesas do cliente

```
// Pagamento por conta do cliente
D  Despesas Reembolsáveis de Clientes [AC]  400,00
C  Bancos Conta Movimento [AC]  400,00
// Reembolso
D  Bancos Conta Movimento [AC]  400,00
C  Despesas Reembolsáveis de Clientes [AC]  400,00
```

> Só com nota/recibo em nome do cliente e nota de débito. Em nome da empresa, o fisco tende a ver receita.

*⬜ Complementado · Base: CPC 47 (agente x principal)*


#### 3.15 Agência: repasse de mídia

```
// Faturamento ao cliente
D  Clientes [AC]  10.000,00
C  Receita de Comissão / Honorários [REC]  2.000,00
C  Veículos de Mídia a Repassar [PC]  8.000,00
// Repasse
D  Veículos de Mídia a Repassar [PC]  8.000,00
C  Bancos Conta Movimento [AC]  8.000,00
```

*⬜ Complementado · Base: Lei 4.680/1965; CPC 47*


#### 3.16 Contrato de longo prazo por percentual de conclusão

```
// Medição de 30% de contrato de 100.000
D  Ativo de Contrato [AC]  30.000,00
C  Receita de Contratos [REC]  30.000,00
// Custos incorridos
D  Custo de Contratos [CUS]  20.000,00
C  Fornecedores / Salários a Pagar [PC]  20.000,00
// Faturamento
D  Clientes [AC]  30.000,00
C  Ativo de Contrato [AC]  30.000,00
```

*⬜ Complementado · Base: CPC 47 itens 35 a 45*


#### 3.17 Contrato oneroso

```
D  Perda Esperada em Contratos [CUS]  5.000,00
C  Provisão para Contratos Onerosos [PC]  5.000,00
```

*⬜ Complementado · Base: CPC 25 itens 66 a 69*


#### 3.18 SaaS: custos de implantação para cumprir contrato

```
// Ativação
D  Custos para Cumprir Contrato [AC]  6.000,00
C  Bancos Conta Movimento [AC]  6.000,00
// Amortização mensal (12 meses)
D  Custo dos Serviços - Amortização de Contratos [CUS]  500,00
C  Custos para Cumprir Contrato [AC]  500,00
```

*⬜ Complementado · Base: CPC 47 itens 95 a 104*


### Clínicas e saúde


#### 3.19 Compra de medicamentos e materiais

```
D  Estoque de Medicamentos e Materiais [AC]  50.000,00
C  Fornecedores [PC]  50.000,00
```

> Nunca direto no custo. Lucro Real no não cumulativo: verificar alíquota zero e monofásico por NCM.

*🟦 Já ensinado · Base: NBC TG 16; regra R5 da sua skill*


#### 3.20 Consumo de medicamentos no paciente

```
D  Custo de Medicamentos Consumidos [CUS]  42.000,00
C  Estoque de Medicamentos e Materiais [AC]  42.000,00
```

*🟦 Já ensinado · Base: CMV por inventário*


#### 3.21 Atendimento a convênio: produção e nota

```
// Produção do mês ainda sem nota
D  Convênios - Produção a Faturar [AC]  90.000,00
C  Receita de Serviços Médicos [REC]  90.000,00
// Nota após o aceite
D  Convênios a Receber [AC]  90.000,00
C  Convênios - Produção a Faturar [AC]  90.000,00
```

*🟦 Já ensinado · Base: CPC 47; R1*


#### 3.22 Glosa de convênio

```
// Estimativa
D  Glosas Estimadas [DED]  4.500,00
C  (-) Provisão para Glosas [AC]  4.500,00
// Glosa definitiva
D  (-) Provisão para Glosas [AC]  4.500,00
C  Convênios a Receber [AC]  4.500,00
// Recurso de glosa recebido
D  Bancos Conta Movimento [AC]  1.000,00
C  Glosas Recuperadas [DED]  1.000,00
```

*🟦 Já ensinado · Base: CPC 47 (contraprestação variável); R1*


#### 3.23 Honorários de médicos PJ

```
D  Honorários Médicos - PJ [CUS]  20.000,00
C  IRRF e CSRF a Recolher [PC]  1.230,00
C  Honorários Médicos a Pagar [PC]  18.770,00
```

> IRRF 1,5% + CSRF 4,65% = 6,15%, se o prestador não for do Simples.

*🟦 Já ensinado · Base: Regra R06*


#### 3.24 Valor de terceiro recebido por ordem judicial

```
D  Depósitos Judiciais / Bancos Vinculados [AC]  30.000,00
C  Valores de Terceiros em Custódia [PC]  30.000,00
```

*🟦 Já ensinado · Base: Regra R3; CPC 25*


---

## 4. Indústria e custos


### Matéria-prima e insumos


#### 4.01 Compra de matéria-prima: Lucro Real, contribuinte do IPI (1.101)

```
D  Estoque de Matérias-Primas [AC]  7.441,50
D  ICMS a Recuperar [AC]  1.800,00
D  IPI a Recuperar [AC]  1.000,00
D  PIS a Recuperar [AC]  135,30
D  COFINS a Recuperar [AC]  623,20
C  Fornecedores [PC]  11.000,00
```

> Produtos 10.000 + IPI 1.000.

*🟩 Pesquisado agora · Base: LC 87/1996; RIPI/2010 art. 226; Lei 14.592/2023*


#### 4.02 Compra de matéria-prima: Lucro Presumido

```
D  Estoque de Matérias-Primas [AC]  8.200,00
D  ICMS a Recuperar [AC]  1.800,00
D  IPI a Recuperar [AC]  1.000,00
C  Fornecedores [PC]  11.000,00
```

*🟦 Já ensinado · Base: LC 87/1996; RIPI/2010 art. 226*


#### 4.03 Compra de matéria-prima: Simples Nacional

```
D  Estoque de Matérias-Primas [AC]  11.000,00
C  Fornecedores [PC]  11.000,00
```

*🟦 Já ensinado · Base: LC 123/2006 art. 23*


#### 4.04 Compra de comerciante atacadista não contribuinte do IPI

```
D  IPI a Recuperar [AC]  500,00
C  Estoque de Matérias-Primas [AC]  500,00
```

> Crédito de 50% da alíquota do IPI sobre o valor da nota, calculado pelo adquirente industrial.

*⬜ Complementado · Base: RIPI/2010 art. 227*


#### 4.05 Devolução de matéria-prima

```
D  Fornecedores [PC]  1.100,00
C  Estoque de Matérias-Primas [AC]  744,15
C  ICMS a Recuperar [AC]  180,00
C  IPI a Recuperar [AC]  100,00
C  PIS a Recuperar [AC]  13,53
C  COFINS a Recuperar [AC]  62,32
```

*⬜ Complementado · Base: RIPI/2010*


#### 4.06 Embalagens e materiais secundários

```
D  Estoque de Embalagens [AC]  1.500,00
C  Fornecedores [PC]  1.500,00
```

*⬜ Complementado · Base: NBC TG 16*


### Produção


#### 4.07 Requisição de matéria-prima

```
D  Produtos em Elaboração [AC]  20.000,00
C  Estoque de Matérias-Primas [AC]  20.000,00
```

*🟩 Pesquisado agora · Base: NBC TG 16 itens 10 a 14*


#### 4.08 Mão de obra direta

```
// Folha da fábrica
D  Mão de Obra Direta (transitória) [CUS]  10.000,00
C  Salários e Encargos a Pagar [PC]  10.000,00
// Apropriação
D  Produtos em Elaboração [AC]  10.000,00
C  Mão de Obra Direta (transitória) [CUS]  10.000,00
```

*🟩 Pesquisado agora · Base: NBC TG 16 item 12*


#### 4.09 Custos indiretos de fabricação: ocorrência

```
D  CIF - Energia, Aluguel, Manutenção, Supervisão [CUS]  6.000,00
D  CIF - Depreciação da Fábrica [CUS]  2.000,00
C  Contas a Pagar [PC]  6.000,00
C  (-) Depreciação Acumulada [ANC]  2.000,00
```

*⬜ Complementado · Base: NBC TG 16 itens 12 e 13*


#### 4.10 CIF: apropriação à produção

```
D  Produtos em Elaboração [AC]  7.000,00
D  Ociosidade / CIF não Absorvido (resultado) [CUS]  1.000,00
C  CIF (cada conta) [CUS]  8.000,00
```

> CIF fixo é rateado pela capacidade normal; a ociosidade anormal vai ao resultado, nunca ao estoque.

*🟩 Pesquisado agora · Base: NBC TG 16 item 13*


#### 4.11 CIF por taxa predeterminada

```
// Aplicação
D  Produtos em Elaboração [AC]  7.500,00
C  CIF Aplicados [CUS]  7.500,00
// Fechamento, CIF real 8.000
D  CIF Aplicados [CUS]  7.500,00
D  Variação de CIF [CUS]  500,00
C  CIF Reais [CUS]  8.000,00
```

*⬜ Complementado · Base: Custeio estimado*


#### 4.12 Conclusão da produção

```
D  Estoque de Produtos Acabados [AC]  37.000,00
C  Produtos em Elaboração [AC]  37.000,00
```

*🟩 Pesquisado agora · Base: NBC TG 16*


#### 4.13 Custo dos produtos vendidos

```
D  Custo dos Produtos Vendidos [CUS]  25.000,00
C  Estoque de Produtos Acabados [AC]  25.000,00
```

*🟩 Pesquisado agora · Base: NBC TG 16 item 34*


#### 4.14 Custo padrão: variação desfavorável

```
D  Variação de Preço / Quantidade de MP [CUS]  600,00
C  Estoque de Matérias-Primas [AC]  600,00
```

*⬜ Complementado · Base: NBC TG 16 item 21*


#### 4.15 Perda normal, perda anormal e sucata

```
// Perda anormal
D  Perdas Anormais de Produção [CUS]  900,00
C  Produtos em Elaboração [AC]  900,00
// Sucata estocada pelo valor líquido de venda, reduzindo o custo
D  Estoque de Sucata [AC]  300,00
C  Produtos em Elaboração [AC]  300,00
// Venda da sucata acima do valor estocado
D  Bancos Conta Movimento [AC]  350,00
C  Estoque de Sucata [AC]  300,00
C  Outras Receitas - Sucata [REC]  50,00
```

> Perda normal fica no custo dos produtos bons, sem lançamento separado.

*⬜ Complementado · Base: NBC TG 16 item 16*


#### 4.16 Coproduto e subproduto

```
D  Estoque de Produto Acabado A [AC]  12.000,00
D  Estoque de Produto Acabado B [AC]  8.000,00
D  Estoque de Subprodutos (valor realizável) [AC]  500,00
C  Produtos em Elaboração [AC]  20.500,00
```

*⬜ Complementado · Base: NBC TG 16 item 14*


#### 4.17 Retrabalho

```
D  Retrabalho Anormal [CUS]  700,00
C  Estoque de Matérias-Primas [AC]  300,00
C  Salários e Encargos a Pagar [PC]  400,00
```

*⬜ Complementado · Base: NBC TG 16*


### Vendas industriais e IPI


#### 4.18 Venda de produto com IPI

```
D  Clientes [AC]  22.000,00
C  Receita Bruta de Vendas de Produtos [REC]  20.000,00
C  IPI a Recolher [PC]  2.000,00
```

> O IPI é cobrado por fora e não é receita. ICMS, PIS e COFINS como na venda do comércio.

*⬜ Complementado · Base: RIPI/2010; CPC 47*


#### 4.19 Apuração do IPI

```
// Compensação
D  IPI a Recolher [PC]  1.000,00
C  IPI a Recuperar [AC]  1.000,00
// Pagamento
D  IPI a Recolher [PC]  1.000,00
C  Bancos Conta Movimento [AC]  1.000,00
```

*⬜ Complementado · Base: RIPI/2010*


#### 4.20 Crédito presumido de IPI na exportação

```
D  Crédito Presumido de IPI [AC]  1.200,00
C  Recuperação de Custos - Crédito Presumido [CUS]  1.200,00
```

> Só para quem apura PIS/COFINS cumulativo na receita de exportação; confirmar vigência.

*⬜ Complementado · Base: Lei 9.363/1996; Lei 10.276/2001*


### Industrialização por encomenda


#### 4.21 Encomendante: remessa (5.901)

```
D  Matéria-Prima em Poder de Terceiros [AC]  10.000,00
C  Estoque de Matérias-Primas [AC]  10.000,00
```

*🟦 Já ensinado · Base: NBC TG 16*


#### 4.22 Encomendante: retorno (1.902 / 1.124)

```
// Retorno do material
D  Estoque de Produtos Acabados [AC]  10.000,00
C  Matéria-Prima em Poder de Terceiros [AC]  10.000,00
// Serviço cobrado, Lucro Real, sem ICMS
D  Estoque de Produtos Acabados [AC]  2.722,50
D  PIS a Recuperar [AC]  49,50
D  COFINS a Recuperar [AC]  228,00
C  Fornecedores [PC]  3.000,00
```

> O retorno simbólico do insumo usa 1.902; 1.124 é o valor cobrado pela industrialização.

*🟦 Já ensinado · Base: NBC TG 16; REsp 1.221.170*


#### 4.23 Industrializador: entrada e receita

```
// Controle do material de terceiro
D  Materiais de Terceiros em Nosso Poder [COMP]  10.000,00
C  Terceiros - Materiais Recebidos [COMP]  10.000,00
// Cobrança do serviço
D  Clientes [AC]  3.000,00
C  Receita de Industrialização por Encomenda [REC]  3.000,00
// Baixa do controle
D  Terceiros - Materiais Recebidos [COMP]  10.000,00
C  Materiais de Terceiros em Nosso Poder [COMP]  10.000,00
```

*⬜ Complementado · Base: CPC 47*


---

## 5. Imobilizado, intangível e investimentos


### Aquisição de imobilizado


#### 5.01 Compra: Simples Nacional (1.551)

```
D  Imobilizado - Máquinas e Equipamentos [ANC]  48.000,00
C  Fornecedores [PC]  48.000,00
```

*🟦 Já ensinado · Base: NBC TG 27 itens 15 a 17*


#### 5.02 Compra: Lucro Presumido, com CIAP

```
D  Imobilizado - Máquinas e Equipamentos [ANC]  39.360,00
D  ICMS a Recuperar - CIAP (circulante, 12/48) [AC]  2.160,00
D  ICMS a Recuperar - CIAP (não circulante, 36/48) [ANC]  6.480,00
C  Fornecedores [PC]  48.000,00
```

*🟦 Já ensinado · Base: LC 87/1996 art. 20, § 5º*


#### 5.03 Compra: Lucro Real, com CIAP e PIS/COFINS

```
D  Imobilizado - Máquinas e Equipamentos [ANC]  35.719,20
D  ICMS a Recuperar - CIAP (circulante) [AC]  2.160,00
D  ICMS a Recuperar - CIAP (não circulante) [ANC]  6.480,00
D  PIS a Recuperar - Imobilizado [AC]  649,44
D  COFINS a Recuperar - Imobilizado [AC]  2.991,36
C  Fornecedores [PC]  48.000,00
```

> Só bens usados na produção ou no serviço. Prazo do crédito (imediato ou pela depreciação): Lei 11.774/2008 art. 1º; conferir por bem.

*🟩 Pesquisado agora · Base: Leis 10.637 e 10.833 art. 3º, VI; Lei 14.592/2023*


#### 5.04 Apropriação mensal do CIAP

```
D  ICMS a Recolher [PC]  180,00
C  ICMS a Recuperar - CIAP [AC]  180,00
```

> Proporção das saídas tributadas; a parte sem direito vai a despesa.

*🟦 Já ensinado · Base: LC 87/1996 art. 20, § 5º (8.640 / 48)*


#### 5.05 Bem de pequeno valor

```
D  Bens de Pequeno Valor [DES]  900,00
C  Fornecedores [PC]  900,00
```

> Unitário até R$ 1.200 ou vida útil até 1 ano. Conjunto que só funciona unido soma tudo.

*🟦 Já ensinado · Base: RIR/2018 art. 313; Lei 12.973/2014*


#### 5.06 Compra financiada (CDC, Finame)

```
// Aquisição: à vista 60.000, total das parcelas 78.000
D  Imobilizado - Veículos [ANC]  60.000,00
D  (-) Juros a Apropriar (CP) [PC]  6.000,00
D  (-) Juros a Apropriar (LP) [PNC]  12.000,00
C  Financiamentos (CP) [PC]  26.000,00
C  Financiamentos (LP) [PNC]  52.000,00
// Juros do mês
D  Juros sobre Financiamentos [DES]  600,00
C  (-) Juros a Apropriar (CP) [PC]  600,00
// Parcela
D  Financiamentos (CP) [PC]  2.166,67
C  Bancos Conta Movimento [AC]  2.166,67
```

*⬜ Complementado · Base: CPC 48; CPC 20*


#### 5.07 Consórcio

```
// Parcelas antes da contemplação
D  Consórcios a Contemplar [ANC]  1.500,00
C  Bancos Conta Movimento [AC]  1.500,00
// Contemplação: bem de 60.000, já pagos 15.000
D  Imobilizado - Veículos [ANC]  60.000,00
C  Consórcios a Contemplar [ANC]  15.000,00
C  Consórcios a Pagar [PC/PNC]  45.000,00
```

> Reajuste posterior da carta sobre o saldo devedor: despesa financeira.

*⬜ Complementado · Base: CPC 48; essência*


#### 5.08 Importação de máquina (3.551)

```
// Entrada: valor aduaneiro 100.000, II 10.000, demais tributos recuperáveis; Lucro Real
D  Imobilizado - Máquinas (valor + II + despesas) [ANC]  113.000,00
D  ICMS a Recuperar - CIAP [AC/ANC]  24.000,00
D  PIS a Recuperar [AC]  2.100,00
D  COFINS a Recuperar [AC]  9.650,00
C  Fornecedores no Exterior [PC]  100.000,00
C  Bancos Conta Movimento (II, tributos e despachante) [AC]  48.750,00
```

> II sempre no custo. Fornecedor pela taxa da data da transação; a variação cambial posterior vai ao resultado. O adicional da COFINS-Importação, quando existir, não gera crédito.

*🟦 Já ensinado · Base: CPC 27; CPC 02; Lei 10.865/2004*


#### 5.09 Imóvel: compra com ITBI e registro

```
D  Terrenos [ANC]  150.000,00
D  Edificações [ANC]  265.000,00
C  Bancos Conta Movimento (preço, ITBI e cartório) [AC]  415.000,00
```

> Separar terreno (não deprecia) de construção.

*⬜ Complementado · Base: CPC 27 item 17*


#### 5.10 Construção em andamento

```
// Gastos da obra
D  Imobilizado em Andamento [ANC]  80.000,00
C  Fornecedores / Bancos [PC]  80.000,00
// Juros do empréstimo da obra, durante a construção
D  Imobilizado em Andamento [ANC]  1.500,00
C  Juros a Pagar [PC]  1.500,00
// Conclusão
D  Edificações [ANC]  81.500,00
C  Imobilizado em Andamento [ANC]  81.500,00
```

*🟦 Já ensinado · Base: CPC 27; CPC 20; R10 da sua skill*


#### 5.11 Benfeitoria em imóvel de terceiros

```
// Conclusão da obra
D  Benfeitorias em Imóveis de Terceiros [ANC]  36.000,00
C  Imobilizado em Andamento [ANC]  36.000,00
// Amortização pelo menor prazo: contrato ou vida útil (36 meses)
D  Amortização de Benfeitorias [DES]  1.000,00
C  (-) Amortização Acumulada de Benfeitorias [ANC]  1.000,00
```

> Imóvel próprio: Edificações, 4% a.a. fiscal.

*🟦 Já ensinado · Base: CPC 27; CPC 06*


#### 5.12 Custo de desmontagem e restauração

```
// Reconhecimento a valor presente
D  Imobilizado - Custo de Desmontagem [ANC]  7.000,00
C  Provisão para Desmontagem [PNC]  7.000,00
// Atualização
D  Despesa Financeira - Desmontagem [DES]  50,00
C  Provisão para Desmontagem [PNC]  50,00
```

*⬜ Complementado · Base: CPC 27 item 16(c); ICPC 12*


#### 5.13 Bem recebido em doação

```
D  Imobilizado [ANC]  5.000,00
C  Receita de Doações Recebidas [REC]  5.000,00
```

> De PF/PJ privada: tributável em geral. ITCMD conforme o estado.

*⬜ Complementado · Base: CPC 07; RIR/2018*


#### 5.14 Comodato

```
// Comodante
D  Bens em Comodato com Terceiros [ANC]  8.000,00
C  Imobilizado [ANC]  8.000,00
// Comodatário (controle)
D  Bens Recebidos em Comodato [COMP]  8.000,00
C  Comodantes [COMP]  8.000,00
```

*⬜ Complementado · Base: CC art. 579*


### Depreciação, reparos e baixa


#### 5.15 Depreciação mensal

```
D  Depreciação (ou CIF, se da fábrica) [DES]  500,00
C  (-) Depreciação Acumulada [ANC]  500,00
```

> Taxas fiscais usuais a.a.: edificações 4%; máquinas, móveis e instalações 10%; veículos e computadores 20%. A contábil segue a vida útil real.

*🟦 Já ensinado · Base: CPC 27 itens 43 a 62; IN RFB 1.700/2017 anexo III*


#### 5.16 Manutenção que aumenta vida útil

```
D  Imobilizado [ANC]  12.000,00
C  Fornecedores [PC]  12.000,00
```

*🟦 Já ensinado · Base: CPC 27 item 13; RIR/2018 art. 354*


#### 5.17 Venda com ganho

```
// Baixa: custo 50.000, depreciação 30.000, venda 26.000
D  Bancos Conta Movimento [AC]  26.000,00
D  (-) Depreciação Acumulada [ANC]  30.000,00
C  Imobilizado [ANC]  50.000,00
C  Ganho na Alienação de Imobilizado [REC]  6.000,00
```

*🟦 Já ensinado · Base: CPC 27 itens 67 a 72*


#### 5.18 Venda com perda

```
D  Bancos Conta Movimento [AC]  15.000,00
D  (-) Depreciação Acumulada [ANC]  30.000,00
D  Perda na Alienação de Imobilizado [DES]  5.000,00
C  Imobilizado [ANC]  50.000,00
```

> Saldo não aproveitado de CIAP na venda antes de 48 meses: baixar para o resultado.

*🟦 Já ensinado · Base: CPC 27*


#### 5.19 Sucateamento, demolição ou obsolescência

```
D  (-) Depreciação Acumulada [ANC]  45.000,00
D  Perda na Baixa de Imobilizado [DES]  5.000,00
C  Imobilizado [ANC]  50.000,00
```

*⬜ Complementado · Base: CPC 27 item 67*


#### 5.20 Sinistro com seguro

```
// Baixa do bem
D  (-) Depreciação Acumulada [ANC]  20.000,00
D  Perda por Sinistro [DES]  40.000,00
C  Imobilizado - Veículos [ANC]  60.000,00
// Indenização aprovada pela seguradora
D  Seguros a Receber [AC]  48.000,00
C  Indenização de Seguros [REC]  48.000,00
```

*⬜ Complementado · Base: CPC 27 item 65; CPC 25*


#### 5.21 Permuta de ativos

```
D  Imobilizado - Novo (valor justo) [ANC]  40.000,00
D  (-) Depreciação Acumulada - Antigo [ANC]  25.000,00
C  Imobilizado - Antigo [ANC]  55.000,00
C  Bancos Conta Movimento (torna) [AC]  5.000,00
C  Ganho na Permuta de Ativos [REC]  5.000,00
```

*⬜ Complementado · Base: CPC 27 itens 24 a 26*


#### 5.22 Impairment

```
// Reconhecimento
D  Perda por Desvalorização [DES]  10.000,00
C  (-) Perda por Desvalorização Acumulada [ANC]  10.000,00
// Reversão (nunca de goodwill)
D  (-) Perda por Desvalorização Acumulada [ANC]  3.000,00
C  Reversão de Perda por Desvalorização [REC]  3.000,00
```

> Adição no LALUR; dedutível na alienação ou baixa.

*🟦 Já ensinado · Base: CPC 01*


#### 5.23 Custo atribuído (adoção inicial)

```
// Mais-valia
D  Imobilizado - Custo Atribuído [ANC]  100.000,00
C  IRPJ e CSLL Diferidos [PNC]  34.000,00
C  Ajustes de Avaliação Patrimonial [PL]  66.000,00
```

> Só na adoção inicial das normas. Reavaliação espontânea está proibida (Lei 11.638/2007).

*⬜ Complementado · Base: ICPC 10*


#### 5.24 Ativo mantido para venda

```
D  Ativo Não Circulante Mantido para Venda [AC]  20.000,00
D  (-) Depreciação Acumulada [ANC]  30.000,00
C  Imobilizado [ANC]  50.000,00
```

> Para de depreciar a partir da classificação.

*⬜ Complementado · Base: CPC 31*


#### 5.25 Exaustão de recursos minerais ou florestais

```
D  Exaustão [CUS]  2.000,00
C  (-) Exaustão Acumulada [ANC]  2.000,00
```

*⬜ Complementado · Base: Lei 6.404/1976 art. 183, § 2º*


### Intangível


#### 5.26 Compra de software, marca ou licença

```
D  Intangível - Softwares / Marcas [ANC]  18.000,00
C  Fornecedores [PC]  18.000,00
```

*⬜ Complementado · Base: CPC 04*


#### 5.27 Assinatura de software (SaaS contratado)

```
D  Assinaturas de Software [DES]  300,00
C  Fornecedores [PC]  300,00
```

*⬜ Complementado · Base: CPC 04; decisões do IFRIC sobre computação em nuvem*


#### 5.28 Desenvolvimento interno de software

```
// Fase de pesquisa
D  Pesquisa [DES]  10.000,00
C  Salários e Fornecedores a Pagar [PC]  10.000,00
// Fase de desenvolvimento, atendidos os seis critérios
D  Intangível em Desenvolvimento [ANC]  40.000,00
C  Salários e Fornecedores a Pagar [PC]  40.000,00
// Entrada em uso
D  Intangível - Software Próprio [ANC]  40.000,00
C  Intangível em Desenvolvimento [ANC]  40.000,00
```

> NBC TG 1000/1001/1002 podem mandar tudo a despesa: verificar a norma adotada pela empresa.

*⬜ Complementado · Base: CPC 04 itens 54 a 67*


#### 5.29 Amortização

```
D  Amortização de Intangível [DES]  300,00
C  (-) Amortização Acumulada [ANC]  300,00
```

*🟦 Já ensinado · Base: CPC 04 itens 97 a 106*


#### 5.30 Concessão ou direito de exploração a prazo

```
// Reconhecimento
D  Intangível - Direito de Exploração [ANC]  240.000,00
C  Obrigações por Concessão [PC/PNC]  240.000,00
// Atualização mensal pelo índice do contrato
D  Atualização Monetária Passiva [DES]  900,00
C  Obrigações por Concessão [PC/PNC]  900,00
```

*🟦 Já ensinado · Base: CPC 04; CPC 12; R11 da sua skill*


### Participações e propriedades


#### 5.31 Compra de participação: controlada/coligada com mais-valia e goodwill

```
D  Investimento - Valor Patrimonial [ANC]  300.000,00
D  Investimento - Mais-Valia de Ativos [ANC]  50.000,00
D  Investimento - Goodwill [ANC]  70.000,00
C  Bancos Conta Movimento [AC]  420.000,00
```

*⬜ Complementado · Base: CPC 15; CPC 18; Lei 12.973/2014 art. 20*


#### 5.32 Compra vantajosa

```
D  Investimento - Valor Patrimonial (valor justo) [ANC]  300.000,00
C  Bancos Conta Movimento [AC]  280.000,00
C  Ganho por Compra Vantajosa [REC]  20.000,00
```

*⬜ Complementado · Base: CPC 15 item 34*


#### 5.33 Equivalência patrimonial: lucro da investida

```
D  Investimento em Coligadas/Controladas [ANC]  40.000,00
C  Resultado Positivo de Equivalência Patrimonial [REC]  40.000,00
```

> 40% de lucro de 100.000. Excluir no LALUR e no LACS.

*🟦 Já ensinado · Base: CPC 18; Lei 6.404/1976 art. 248*


#### 5.34 Equivalência patrimonial: prejuízo

```
D  Resultado Negativo de Equivalência Patrimonial [DES]  20.000,00
C  Investimento em Coligadas/Controladas [ANC]  20.000,00
```

> Adicionar no LALUR e no LACS.

*🟦 Já ensinado · Base: CPC 18*


#### 5.35 Dividendos de investida pela equivalência

```
D  Dividendos a Receber / Bancos [AC]  12.000,00
C  Investimento em Coligadas/Controladas [ANC]  12.000,00
```

> Não é receita.

*🟦 Já ensinado · Base: CPC 18 item 10*


#### 5.36 Realização da mais-valia

```
D  Realização de Mais-Valia (resultado de equivalência) [DES]  400,00
C  Investimento - Mais-Valia de Ativos [ANC]  400,00
```

*⬜ Complementado · Base: CPC 18 item 32; Lei 12.973/2014*


#### 5.37 Venda de participação societária

```
D  Bancos Conta Movimento [AC]  350.000,00
C  Investimento em Coligadas/Controladas [ANC]  320.000,00
C  Ganho na Alienação de Investimentos [REC]  30.000,00
```

*⬜ Complementado · Base: CPC 18*


#### 5.38 Propriedade para investimento

```
// Compra
D  Propriedades para Investimento [ANC]  500.000,00
C  Bancos Conta Movimento [AC]  500.000,00
// Aluguel
D  Aluguéis a Receber [AC]  3.000,00
C  Receita de Aluguéis [REC]  3.000,00
// Valor justo, se adotado
D  Propriedades para Investimento [ANC]  20.000,00
C  Ganho de Ajuste a Valor Justo [REC]  20.000,00
```

> Ganho de valor justo em subconta para diferir IRPJ/CSLL (Lei 12.973/2014 art. 13).

*⬜ Complementado · Base: CPC 28*


---

## 6. Financeiro


### Caixa e bancos


#### 6.01 Fundo fixo de caixa

```
// Constituição
D  Fundo Fixo de Caixa [AC]  1.000,00
C  Bancos Conta Movimento [AC]  1.000,00
// Reposição, com comprovantes
D  Despesas Diversas (por natureza) [DES]  650,00
C  Bancos Conta Movimento [AC]  650,00
```

*⬜ Complementado · Base: ITG 2000 (R1)*


#### 6.02 Saque ou transferência entre contas próprias

```
D  Caixa / Banco B [AC]  2.000,00
C  Banco A [AC]  2.000,00
```

*⬜ Complementado · Base: ITG 2000 (R1)*


#### 6.03 Tarifa bancária

```
D  Tarifas Bancárias [DES]  60,00
C  Bancos Conta Movimento [AC]  60,00
```

*🟦 Já ensinado · Base: Regime de competência*


#### 6.04 Cheque especial (saldo negativo)

```
// Reclassificação no balanço
D  Bancos Conta Movimento [AC]  5.000,00
C  Empréstimos - Conta Garantida [PC]  5.000,00
// Encargos
D  Juros e IOF sobre Conta Garantida [DES]  180,00
C  Bancos Conta Movimento [AC]  180,00
```

*⬜ Complementado · Base: NBC TG 26*


#### 6.05 Cheque devolvido

```
D  Cheques Devolvidos a Receber [AC]  800,00
C  Bancos Conta Movimento [AC]  800,00
```

*⬜ Complementado · Base: CPC 48*


#### 6.06 Diferença de caixa: falta e sobra

```
// Falta atribuída ao empregado
D  Valores a Receber de Empregados [AC]  50,00
C  Caixa [AC]  50,00
// Sobra não identificada
D  Caixa [AC]  30,00
C  Outras Receitas - Sobras de Caixa [REC]  30,00
```

*⬜ Complementado · Base: CPC 25; CLT art. 462*


#### 6.07 Entrada bancária não identificada

```
D  Bancos Conta Movimento [AC]  1.500,00
C  Créditos a Identificar / Adiantamento de Clientes [PC]  1.500,00
```

> Regularizar com o cliente antes do fechamento. Sem prova de origem, há presunção de omissão de receita (Lei 9.430/1996 art. 42).

*🟦 Já ensinado · Base: Regra do seu material de Open Finance*


#### 6.08 Saída bancária não identificada

```
D  Débitos a Identificar (transitória) [AC]  1.500,00
C  Bancos Conta Movimento [AC]  1.500,00
```

> ✏️ Seu roteiro mandava direto a "Antecipação de Lucro". Mude só depois da confirmação do sócio: numa conciliação sua, só cerca de 32% das saídas lançadas assim eram de fato distribuição; o resto eram tributos, boletos e tarifas.

*🟦 Já ensinado · Base: Ajuste ao critério do seu material*


#### 6.09 Despesa paga sem nota fiscal: nota vai chegar

```
// Débito no banco
D  Despesas a Regularizar [AC]  700,00
C  Bancos Conta Movimento [AC]  700,00
// Nota recebida
D  Despesa (por natureza) [DES]  700,00
C  Despesas a Regularizar [AC]  700,00
```

*🟦 Já ensinado · Base: ITG 2000 (R1); RIR/2018 art. 311*


#### 6.10 Despesa paga sem nota fiscal: nota não virá

```
D  Despesa (por natureza) [DES]  700,00
C  Bancos Conta Movimento [AC]  700,00
```

> Juntar contrato, recibo e memorando. No Lucro Real, adicionar no LALUR se não houver documento hábil.

*🟦 Já ensinado · Base: RIR/2018 art. 311*


### Aplicações financeiras


#### 6.11 Aplicação em renda fixa

```
// Aplicação
D  Aplicações Financeiras [AC]  50.000,00
C  Bancos Conta Movimento [AC]  50.000,00
// Rendimento por competência
D  Aplicações Financeiras [AC]  400,00
C  Rendimentos de Aplicações Financeiras [REC]  400,00
// Resgate com IRRF
D  Bancos Conta Movimento [AC]  50.310,00
D  IRRF a Compensar [AC]  90,00
C  Aplicações Financeiras [AC]  50.400,00
```

> Simples Nacional: IRRF é definitivo, então D Despesa com IRRF. Lucro Real no não cumulativo: PIS 0,65% e COFINS 4% sobre receita financeira.

*🟦 Já ensinado · Base: CPC 48*


#### 6.12 Ações e fundos a valor justo

```
// Alta
D  Títulos a Valor Justo por Resultado [AC]  1.000,00
C  Ganho de Ajuste a Valor Justo [REC]  1.000,00
// Queda
D  Perda de Ajuste a Valor Justo [DES]  600,00
C  Títulos a Valor Justo por Resultado [AC]  600,00
```

> Em ORA, a contrapartida é o PL.

*⬜ Complementado · Base: CPC 48*


#### 6.13 Venda de ações

```
D  Bancos Conta Movimento [AC]  12.000,00
C  Títulos a Valor Justo por Resultado [AC]  11.000,00
C  Ganho na Venda de Títulos [REC]  1.000,00
```

*⬜ Complementado · Base: CPC 48; IN RFB 1.585/2015*


#### 6.14 Capitalização bancária (título)

```
// Aquisição, parte de sorteio e carregamento
D  Títulos de Capitalização [AC]  900,00
D  Despesas Financeiras - Capitalização [DES]  100,00
C  Bancos Conta Movimento [AC]  1.000,00
```

*⬜ Complementado · Base: CPC 48*


#### 6.15 Criptoativos

```
D  Intangível - Criptoativos [ANC]  10.000,00
C  Bancos Conta Movimento [AC]  10.000,00
```

> Para quem negocia habitualmente, estoque (CPC 16).

*⬜ Complementado · Base: CPC 04 (regra geral); OCPC 10*


### Empréstimos e financiamentos


#### 6.16 Captação com tarifas e IOF

```
D  Bancos Conta Movimento [AC]  97.000,00
D  (-) Custos de Transação a Apropriar [PC/PNC]  3.000,00
C  Empréstimos Bancários (CP) [PC]  40.000,00
C  Empréstimos Bancários (LP) [PNC]  60.000,00
// Apropriação do custo de transação
D  Despesas Financeiras - Custos de Captação [DES]  125,00
C  (-) Custos de Transação a Apropriar [PC/PNC]  125,00
```

*⬜ Complementado · Base: CPC 08; CPC 48*


#### 6.17 Juros por competência

```
D  Juros sobre Empréstimos [DES]  1.300,00
C  Juros a Pagar [PC]  1.300,00
```

*🟦 Já ensinado · Base: CPC 48; R13 da sua skill*


#### 6.18 Pagamento da parcela (principal + juros)

```
D  Empréstimos Bancários (CP) [PC]  3.333,33
D  Juros a Pagar [PC]  1.300,00
C  Bancos Conta Movimento [AC]  4.633,33
```

> Nunca lançar a parcela inteira em despesa nem inteira no principal.

*🟦 Já ensinado · Base: Modelo dos seus contratos SAC*


#### 6.19 Transferência de longo para curto prazo

```
D  Empréstimos Bancários (LP) [PNC]  3.333,33
C  Empréstimos Bancários (CP) [PC]  3.333,33
```

*⬜ Complementado · Base: NBC TG 26 item 69*


#### 6.20 Renegociação com desconto

```
D  Empréstimos Bancários (dívida antiga) [PC/PNC]  50.000,00
C  Empréstimos Bancários (dívida nova) [PC/PNC]  42.000,00
C  Ganho na Renegociação de Dívidas [REC]  8.000,00
```

*⬜ Complementado · Base: CPC 48 item 3.3.3*


#### 6.21 Desconto de duplicatas

```
// Liberação
D  Bancos Conta Movimento [AC]  9.500,00
D  (-) Encargos a Apropriar [PC]  500,00
C  Duplicatas Descontadas [PC]  10.000,00
// Encargos no prazo
D  Juros sobre Desconto de Duplicatas [DES]  500,00
C  (-) Encargos a Apropriar [PC]  500,00
// Cliente pagou ao banco
D  Duplicatas Descontadas [PC]  10.000,00
C  Clientes [AC]  10.000,00
// Alternativa: cliente não pagou
D  Duplicatas Descontadas [PC]  10.000,00
C  Bancos Conta Movimento [AC]  10.000,00
```

*⬜ Complementado · Base: CPC 48 (sem desreconhecimento quando há coobrigação)*


#### 6.22 Factoring ou cessão sem coobrigação

```
D  Bancos Conta Movimento [AC]  9.300,00
D  Despesa com Cessão de Recebíveis [DES]  700,00
C  Clientes [AC]  10.000,00
```

*⬜ Complementado · Base: CPC 48 item 3.2.6*


#### 6.23 Risco sacado (confirming)

```
D  Fornecedores [PC]  10.000,00
C  Fornecedores - Risco Sacado (ou Empréstimos) [PC]  10.000,00
```

> Reclassificar para dívida financeira se prazo ou condições mudarem substancialmente.

*⬜ Complementado · Base: CPC 03; CPC 40 (acordos de financiamento de fornecedores)*


#### 6.24 Debêntures

```
// Emissão com prêmio
D  Bancos Conta Movimento [AC]  102.000,00
C  Debêntures a Pagar [PNC]  100.000,00
C  Prêmio na Emissão a Apropriar [PNC]  2.000,00
// Apropriação do prêmio
D  Prêmio na Emissão a Apropriar [PNC]  100,00
C  Despesas Financeiras (redução) [DES]  100,00
```

*⬜ Complementado · Base: CPC 08; CPC 48*


#### 6.25 Fatura de cartão de crédito corporativo

```
// Cada compra, na data
D  Despesa por Natureza (ou Imobilizado / Estoque) [DES]  1.200,00
C  Cartão de Crédito a Pagar [PC]  1.200,00
// Pagamento da fatura
D  Cartão de Crédito a Pagar [PC]  1.200,00
C  Bancos Conta Movimento [AC]  1.200,00
```

> Não lançar a fatura como uma despesa única. Item sem nota: ver despesa sem nota.

*🟦 Já ensinado · Base: ITG 2000 (R1)*


### Câmbio, valor presente e derivativos


#### 6.26 Variação cambial de passivo

```
// Real desvalorizou
D  Variação Cambial Passiva [DES]  2.000,00
C  Fornecedores no Exterior [PC]  2.000,00
// Real valorizou
D  Fornecedores no Exterior [PC]  800,00
C  Variação Cambial Ativa [REC]  800,00
```

*⬜ Complementado · Base: CPC 02*


#### 6.27 Ajuste a valor presente: venda

```
// Venda a longo prazo de 120.000, valor presente 100.000
D  Clientes LP [ANC]  120.000,00
C  Receita Bruta de Vendas [REC]  120.000,00
D  (-) Ajuste a Valor Presente sobre Vendas [DED]  20.000,00
C  (-) AVP a Apropriar - Clientes [ANC]  20.000,00
// Reversão mensal
D  (-) AVP a Apropriar - Clientes [ANC]  800,00
C  Receita Financeira - AVP [REC]  800,00
```

*🟦 Já ensinado · Base: CPC 12; Lei 12.973/2014 art. 4º*


#### 6.28 Ajuste a valor presente: compra

```
// Compra
D  Estoque / Imobilizado [AC]  100.000,00
D  (-) AVP a Apropriar - Fornecedores [PNC]  20.000,00
C  Fornecedores LP [PNC]  120.000,00
// Reversão
D  Despesa Financeira - AVP [DES]  800,00
C  (-) AVP a Apropriar - Fornecedores [PNC]  800,00
```

*⬜ Complementado · Base: CPC 12; Lei 12.973/2014 art. 5º*


#### 6.29 Derivativo sem hedge accounting (swap, NDF)

```
// Marcação positiva
D  Derivativos Ativos [AC]  1.500,00
C  Ganho com Derivativos [REC]  1.500,00
// Marcação negativa
D  Perda com Derivativos [DES]  900,00
C  Derivativos Passivos [PC]  900,00
```

*⬜ Complementado · Base: CPC 48*


#### 6.30 Hedge de fluxo de caixa, parte eficaz

```
D  Derivativos Ativos [AC]  1.500,00
C  Outros Resultados Abrangentes - Hedge [PL]  1.500,00
```

*⬜ Complementado · Base: CPC 48 item 6.5.11*


### Clientes e perdas


#### 6.31 Perda estimada de crédito (PECLD)

```
// Constituição
D  Perda Estimada com Créditos [DES]  2.000,00
C  (-) PECLD [AC]  2.000,00
// Reversão
D  (-) PECLD [AC]  500,00
C  Reversão de PECLD [REC]  500,00
```

> Adicionada no LALUR; a dedução segue a Lei 9.430/1996 art. 9º a 12.

*⬜ Complementado · Base: CPC 48 item 5.5*


#### 6.32 Baixa do cliente incobrável

```
D  (-) PECLD [AC]  1.500,00
C  Clientes [AC]  1.500,00
```

*⬜ Complementado · Base: CPC 48 item 5.4.4*


#### 6.33 Recebimento de crédito já baixado

```
D  Bancos Conta Movimento [AC]  600,00
C  Recuperação de Créditos Baixados [REC]  600,00
```

*⬜ Complementado · Base: Lei 9.430/1996 art. 12*


#### 6.34 Dação em pagamento recebida

```
D  Imobilizado / Bens Recebidos em Dação [ANC]  9.000,00
D  (-) PECLD [AC]  1.000,00
C  Clientes [AC]  10.000,00
```

*⬜ Complementado · Base: CC art. 356*


#### 6.35 Adiantamento a fornecedor

```
// Pagamento
D  Adiantamento a Fornecedores [AC]  3.000,00
C  Bancos Conta Movimento [AC]  3.000,00
// Chegada a nota (D Estoque ou Despesa / C Fornecedores), compensar
D  Fornecedores [PC]  3.000,00
C  Adiantamento a Fornecedores [AC]  3.000,00
```

*🟦 Já ensinado · Base: CPC 00*


#### 6.36 Títulos em cobrança simples ou caução

```
D  Clientes - Títulos em Cobrança/Caução [AC]  10.000,00
C  Clientes - Carteira [AC]  10.000,00
```

*⬜ Complementado · Base: Controle*


---

## 7. Despesas do dia a dia, contratos e provisões


### Despesas operacionais


#### 7.01 Despesa a prazo (água, energia, internet, contador, marketing)

```
// Competência
D  Despesa por Natureza [DES]  500,00
C  Contas a Pagar [PC]  500,00
// Pagamento
D  Contas a Pagar [PC]  500,00
C  Bancos Conta Movimento [AC]  500,00
```

*🟦 Já ensinado · Base: Regime de competência*


#### 7.02 Energia elétrica: Lucro Real

```
// Conta de 1.000 com ICMS de 180, sem direito a crédito de ICMS
D  Energia Elétrica [DES]  924,15
D  PIS a Recuperar [AC]  13,53
D  COFINS a Recuperar [AC]  62,32
C  Contas a Pagar [PC]  1.000,00
```

> ✏️ O crédito alcança a energia consumida nos estabelecimentos da empresa, não só a da produção. Já o crédito de ICMS é, em regra, só da parcela industrial.

*🟩 Pesquisado agora · Base: Lei 10.833/2003 art. 3º, III; Lei 10.637/2002 art. 3º, IX; Lei 14.592/2023*


#### 7.03 Material de uso e consumo (1.556)

```
D  Material de Uso e Consumo [DES]  350,00
C  Fornecedores [PC]  350,00
```

> ICMS sem crédito até 2033 (LC 171/2019). Se o volume for relevante, passar por almoxarifado.

*🟦 Já ensinado · Base: LC 87/1996 art. 33, I*


#### 7.04 Almoxarifado

```
// Compra
D  Almoxarifado [AC]  2.000,00
C  Fornecedores [PC]  2.000,00
// Requisição
D  Material de Consumo [DES]  400,00
C  Almoxarifado [AC]  400,00
```

*⬜ Complementado · Base: NBC TG 16*


#### 7.05 Aluguel pago a pessoa física

```
D  Aluguéis [DES]  6.000,00
C  IRRF sobre Aluguéis a Recolher [PC]  500,00
C  Aluguéis a Pagar [PC]  5.500,00
```

> ✏️ IRRF pela tabela progressiva mensal (valor acima é hipotético), DARF 3208, e não 15% fixo como está em uma referência da sua skill tributária.

*⬜ Complementado · Base: Lei 7.713/1988; RIR/2018*


#### 7.06 Seguro ou assinatura anual

```
// Contratação
D  Despesas Antecipadas - Seguros [AC]  2.400,00
C  Seguros a Pagar [PC]  2.400,00
// Apropriação mensal
D  Seguros [DES]  200,00
C  Despesas Antecipadas - Seguros [AC]  200,00
```

*⬜ Complementado · Base: CPC 00 (despesa antecipada)*


#### 7.07 IPTU e IPVA

```
// Fato gerador (1º de janeiro)
D  Despesas Antecipadas - IPTU/IPVA [AC]  3.600,00
C  IPTU/IPVA a Pagar [PC]  3.600,00
// Apropriação mensal
D  IPTU/IPVA [DES]  300,00
C  Despesas Antecipadas - IPTU/IPVA [AC]  300,00
```

> Pela ICPC 19, há quem reconheça tudo no resultado em janeiro nas demonstrações pelas normas completas: definir a política.

*⬜ Complementado · Base: CTN art. 32; ICPC 19*


#### 7.08 Adiantamento para viagem

```
// Entrega
D  Adiantamentos para Viagens [AC]  1.000,00
C  Bancos Conta Movimento [AC]  1.000,00
// Prestação de contas com devolução
D  Viagens e Hospedagem [DES]  850,00
D  Caixa / Bancos [AC]  150,00
C  Adiantamentos para Viagens [AC]  1.000,00
```

*⬜ Complementado · Base: ITG 2000 (R1)*


#### 7.09 Multas de trânsito e fiscais

```
D  Multas Indedutíveis [DES]  300,00
C  Contas a Pagar [PC]  300,00
```

> Multa punitiva: adicionar. Multa de mora fiscal, compensatória: dedutível.

*⬜ Complementado · Base: Lei 9.249/1995 art. 13; RIR/2018 art. 352*


#### 7.10 Confraternização e refeições de sócios

```
D  Confraternizações (adição no LALUR) [DES]  2.000,00
C  Contas a Pagar [PC]  2.000,00
```

*🟦 Já ensinado · Base: Lei 9.249/1995 art. 13*


#### 7.11 Patrocínio e doação incentivada

```
// Doação
D  Doações e Patrocínios Incentivados [DES]  1.000,00
C  Bancos Conta Movimento [AC]  1.000,00
// Dedução do IRPJ devido (Lucro Real)
D  IRPJ a Recolher [PC]  1.000,00
C  IRPJ - Incentivos Fiscais (redução) [DES]  1.000,00
```

*⬜ Complementado · Base: Lei 8.313/1991; ECA; Lei 9.249/1995 art. 13*


#### 7.12 Royalties e franquia

```
// Franqueado: taxa inicial
D  Intangível - Direito de Franquia [ANC]  60.000,00
C  Bancos Conta Movimento [AC]  60.000,00
// Franqueado: royalties mensais
D  Royalties [DES]  3.000,00
C  Royalties a Pagar [PC]  3.000,00
// Franqueador
D  Franqueados a Receber [AC]  3.000,00
C  Receita de Royalties [REC]  3.000,00
```

*⬜ Complementado · Base: CPC 47; Lei 13.966/2019*


#### 7.13 Caução de aluguel paga

```
D  Depósitos em Garantia [ANC]  9.000,00
C  Bancos Conta Movimento [AC]  9.000,00
```

*⬜ Complementado · Base: CPC 48*


### Serviços tomados com retenção


#### 7.14 Serviço PJ com IRRF, CSRF e ISS retido

```
// Nota de 10.000
D  Serviços de Terceiros - PJ [DES]  10.000,00
C  IRRF a Recolher [PC]  150,00
C  CSRF a Recolher (PIS, COFINS e CSLL) [PC]  465,00
C  ISS Retido a Recolher [PC]  500,00
C  Fornecedores [PC]  8.885,00
// Recolhimento
D  IRRF a Recolher [PC]  150,00
D  CSRF a Recolher (PIS, COFINS e CSLL) [PC]  465,00
D  ISS Retido a Recolher [PC]  500,00
C  Bancos Conta Movimento [AC]  1.115,00
```

> Tomador do Simples não retém CSRF. Prestador do Simples não sofre IRRF nem CSRF.

*🟦 Já ensinado · Base: IN SRF 459/2004; RIR/2018 art. 714; LC 116/2003*


#### 7.15 Cessão de mão de obra com INSS de 11%

```
D  Serviços de Limpeza / Vigilância [DES]  10.000,00
C  INSS Retido de Terceiros a Recolher [PC]  1.100,00
C  Fornecedores [PC]  8.900,00
```

*🟦 Já ensinado · Base: Lei 8.212/1991 art. 31*


#### 7.16 Autônomo (RPA)

```
// Pagamento de 2.000 (IRRF hipotético zero)
D  Serviços de Terceiros - PF [DES]  2.000,00
C  INSS Contribuinte Individual a Recolher [PC]  220,00
C  Autônomos a Pagar [PC]  1.780,00
// Patronal de 20%
D  INSS Patronal sobre Autônomos [DES]  400,00
C  INSS a Recolher [PC]  400,00
```

> Transportador autônomo tem base de INSS de 20% do frete. Simples (exceto Anexo IV) não tem patronal.

*⬜ Complementado · Base: Lei 8.212/1991 art. 22, III; RIR/2018*


### Arrendamentos e aluguéis


#### 7.17 Arrendatário: reconhecimento pelo CPC 06 (R2)

```
// 36 parcelas de 1.000; valor presente 30.600
D  Ativo de Direito de Uso [ANC]  30.600,00
D  (-) Juros a Apropriar - Arrendamento [PC/PNC]  5.400,00
C  Passivo de Arrendamento [PC/PNC]  36.000,00
// Juros do 1º mês
D  Juros sobre Arrendamento [DES]  277,32
C  (-) Juros a Apropriar - Arrendamento [PC/PNC]  277,32
// Pagamento
D  Passivo de Arrendamento [PC/PNC]  1.000,00
C  Bancos Conta Movimento [AC]  1.000,00
// Depreciação (30.600 / 36)
D  Depreciação de Direito de Uso [DES]  850,00
C  (-) Depreciação Acumulada - Direito de Uso [ANC]  850,00
```

> Isentos: prazo até 12 meses e baixo valor. Quem adota NBC TG 1000, 1001 ou 1002 deve ver a regra própria; em geral, aluguel operacional segue em despesa.

*🟩 Pesquisado agora · Base: CPC 06 (R2) itens 22 a 28*


#### 7.18 Aluguel em despesa (isento, ou PME)

```
D  Aluguéis [DES]  1.000,00
C  Aluguéis a Pagar [PC]  1.000,00
```

*⬜ Complementado · Base: CPC 06 (R2) item 6*


#### 7.19 Baixa antecipada do arrendamento

```
D  Passivo de Arrendamento (líquido) [PC/PNC]  12.000,00
D  (-) Depreciação Acumulada - Direito de Uso [ANC]  19.000,00
C  Ativo de Direito de Uso [ANC]  30.600,00
C  Ganho na Baixa de Arrendamento [REC]  400,00
```

*⬜ Complementado · Base: CPC 06 (R2) itens 44 a 46*


#### 7.20 Arrendador operacional

```
D  Aluguéis a Receber [AC]  3.000,00
C  Receita de Aluguéis [REC]  3.000,00
```

*⬜ Complementado · Base: CPC 06 (R2) item 81*


#### 7.21 Arrendador financeiro

```
D  Arrendamentos a Receber (líquido) [AC/ANC]  60.000,00
C  Imobilizado / Estoque [ANC]  52.000,00
C  Resultado na Transferência do Bem [REC]  8.000,00
```

*⬜ Complementado · Base: CPC 06 (R2) itens 67 a 75*


### Provisões e contingências


#### 7.22 Contingência trabalhista, cível ou fiscal provável

```
// Constituição
D  Provisão para Contingências [DES]  15.000,00
C  Provisão para Contingências [PNC]  15.000,00
// Pagamento por 13.000 e reversão do excesso
D  Provisão para Contingências [PNC]  15.000,00
C  Bancos Conta Movimento [AC]  13.000,00
C  Reversão de Provisão [REC]  2.000,00
```

> Provável: provisiona. Possível: só nota explicativa. Remota: nada. Adicionar no LALUR até realizar.

*🟦 Já ensinado · Base: CPC 25 item 14*


#### 7.23 Depósito judicial e recursal

```
// Depósito
D  Depósitos Judiciais [ANC]  12.000,00
C  Bancos Conta Movimento [AC]  12.000,00
// Atualização
D  Depósitos Judiciais [ANC]  90,00
C  Atualização de Depósitos Judiciais [REC]  90,00
// Perda da ação, com provisão existente
D  Provisão para Contingências [PNC]  12.090,00
C  Depósitos Judiciais [ANC]  12.090,00
```

*⬜ Complementado · Base: CPC 25; CLT art. 899*


#### 7.24 Garantia de produtos

```
// Estimativa
D  Despesa com Garantias [DES]  1.000,00
C  Provisão para Garantias [PC]  1.000,00
// Uso
D  Provisão para Garantias [PC]  300,00
C  Estoque de Peças [AC]  300,00
```

*⬜ Complementado · Base: CPC 25; CPC 47*


#### 7.25 Ativo contingente (ganho de ação)

```
// Só quando praticamente certo (em regra, trânsito em julgado)
D  Créditos Judiciais a Receber [AC/ANC]  20.000,00
C  Recuperação de Tributos / Receitas Judiciais [REC]  20.000,00
```

*🟦 Já ensinado · Base: CPC 25 itens 31 a 35*


#### 7.26 Desfalque ou furto por empregado

```
D  Perdas por Desfalque [DES]  4.000,00
C  Caixa / Estoque [AC]  4.000,00
```

> Dedutível só com inquérito trabalhista ou queixa à autoridade policial.

*⬜ Complementado · Base: CPC 25; RIR/2018 art. 376*


### Correção de lançamentos


#### 7.27 Estorno

```
D  Fornecedores [PC]  500,00
C  Despesa lançada em duplicidade [DES]  500,00
```

> Lançamento inverso, com data e número do original no histórico.

*🟦 Já ensinado · Base: ITG 2000 (R1) item 33*


#### 7.28 Transferência (conta errada)

```
D  Imobilizado (conta correta) [ANC]  3.000,00
C  Despesa (conta errada) [DES]  3.000,00
```

*🟦 Já ensinado · Base: ITG 2000 (R1) item 34*


#### 7.29 Complementação (valor a menor)

```
D  Despesa (diferença) [DES]  90,00
C  Fornecedores [PC]  90,00
```

*🟦 Já ensinado · Base: ITG 2000 (R1) item 35*


---

## 8. Tributos sobre o lucro, Simples e parcelamentos


### Simples Nacional e MEI


#### 8.01 DAS: competência e pagamento

```
// Competência
D  (-) Simples Nacional [DED]  1.200,00
C  Simples Nacional a Recolher [PC]  1.200,00
// Pagamento
D  Simples Nacional a Recolher [PC]  1.200,00
C  Bancos Conta Movimento [AC]  1.200,00
```

> ✏️ No seu roteiro de Open Finance, "D DAS / C DAS a Pagar" estava ligado ao débito no banco. Esse é o lançamento da apuração; o do extrato é D DAS a Recolher / C Banco.

*🟩 Pesquisado agora · Base: OT CFC 04/2026, itens 6 e 7*


#### 8.02 DAS pago em atraso

```
D  Simples Nacional a Recolher [PC]  1.200,00
D  Multa de Mora Fiscal [DES]  60,00
D  Juros de Mora (Selic) [DES]  15,00
C  Bancos Conta Movimento [AC]  1.275,00
```

*🟩 Pesquisado agora · Base: LC 123/2006 art. 21*


#### 8.03 DAS-MEI

```
D  DAS-MEI (INSS, ISS e ICMS fixos) [DES]  87,05
C  DAS-MEI a Recolher [PC]  87,05
```

> 5% do salário mínimo de 1.621,00 + ICMS 1,00 + ISS 5,00. MEI é dispensado de escrituração, mas precisa dela para distribuir lucro isento acima da presunção.

*⬜ Complementado · Base: LC 123/2006 art. 18-A*


#### 8.04 Excesso de sublimite: ICMS/ISS por fora

```
D  ICMS / ISS sobre Vendas [DED]  900,00
C  ICMS / ISS a Recolher [PC]  900,00
```

*⬜ Complementado · Base: LC 123/2006 art. 19 e 20*


### IRPJ, CSLL, PIS e COFINS


#### 8.05 Lucro Presumido: provisão trimestral

```
// Serviços, receita trimestral de 100.000, presunção de 32%
D  IRPJ [DES]  4.800,00
D  CSLL [DES]  2.880,00
C  IRPJ a Recolher [PC]  4.800,00
C  CSLL a Recolher [PC]  2.880,00
```

> Adicional de 10% sobre a base acima de 60.000 no trimestre. A LC 224/2025 majorou em 10% os percentuais de presunção acima de certo patamar de receita: conferir.

*⬜ Complementado · Base: Lei 9.249/1995 art. 15 e 20; Lei 9.430/1996*


#### 8.06 Lucro Real trimestral

```
// Provisão (caso Alfa Ltda. do seu curso)
D  CSLL [DES]  27.198,00
D  IRPJ [DES]  46.885,00
C  CSLL a Recolher [PC]  27.198,00
C  IRPJ a Recolher [PC]  46.885,00
```

> CSLL e IRPJ são adicionados na apuração (não dedutíveis).

*🟦 Já ensinado · Base: RIR/2018; IN RFB 1.700/2017*


#### 8.07 Lucro Real anual: estimativas

```
// Estimativa mensal
D  Antecipações de IRPJ e CSLL [AC]  5.000,00
C  Bancos Conta Movimento [AC]  5.000,00
// Ajuste em 31/12: devido 58.000, estimativas 60.000
D  IRPJ e CSLL [DES]  58.000,00
D  Saldo Negativo de IRPJ e CSLL a Compensar [AC]  2.000,00
C  Antecipações de IRPJ e CSLL [AC]  60.000,00
```

*🟦 Já ensinado · Base: Lei 9.430/1996 art. 2º*


#### 8.08 Pagamento de IRPJ/CSLL em quotas

```
D  IRPJ a Recolher [PC]  1.600,00
D  Juros Selic sobre Quotas [DES]  16,00
C  Bancos Conta Movimento [AC]  1.616,00
```

*⬜ Complementado · Base: Lei 9.430/1996 art. 5º*


#### 8.09 Tributos diferidos: passivo

```
D  IRPJ e CSLL Diferidos [DES]  3.400,00
C  IRPJ e CSLL Diferidos [PNC]  3.400,00
```

*⬜ Complementado · Base: CPC 32*


#### 8.10 Tributos diferidos: ativo (prejuízo fiscal e adições temporárias)

```
D  IRPJ e CSLL Diferidos [ANC]  10.200,00
C  IRPJ e CSLL Diferidos [DES]  10.200,00
```

> Só com expectativa demonstrada de lucro tributável futuro. O prejuízo fiscal em si é controle da Parte B.

*🟦 Já ensinado · Base: CPC 32*


#### 8.11 PIS/COFINS não cumulativo: apuração

```
// Compensação dos créditos
D  PIS a Recolher [PC]  907,50
D  COFINS a Recolher [PC]  4.180,00
C  PIS a Recuperar [AC]  907,50
C  COFINS a Recuperar [AC]  4.180,00
// Pagamento do saldo
D  PIS a Recolher [PC]  1.980,00
D  COFINS a Recolher [PC]  9.120,00
C  Bancos Conta Movimento [AC]  11.100,00
```

*🟦 Já ensinado · Base: Leis 10.637/2002 e 10.833/2003*


#### 8.12 PIS/COFINS sobre receita financeira (não cumulativo)

```
D  PIS/COFINS sobre Receitas Financeiras [DES]  46,50
C  PIS a Recolher [PC]  6,50
C  COFINS a Recolher [PC]  40,00
```

> 0,65% e 4% sobre 1.000.

*⬜ Complementado · Base: Decreto 8.426/2015*


#### 8.13 CPRB (desoneração da folha, transição)

```
D  CPRB sobre Receita Bruta [DED]  1.000,00
C  CPRB a Recolher [PC]  1.000,00
```

> Reoneração gradual até 2027: parte sobre receita e parte sobre folha. Conferir percentuais do ano.

*⬜ Complementado · Base: Lei 12.546/2011; Lei 14.973/2024*


### Créditos, compensações e parcelamentos


#### 8.14 Tributo pago em duplicidade ou a maior

```
// Reconhecimento
D  Tributos Pagos a Maior a Compensar [AC]  1.500,00
C  Bancos Conta Movimento [AC]  1.500,00
// Selic sobre o crédito
D  Tributos Pagos a Maior a Compensar [AC]  45,00
C  Juros Selic sobre Indébito [REC]  45,00
// Compensação por PER/DCOMP
D  Tributo Federal a Recolher [PC]  1.545,00
C  Tributos Pagos a Maior a Compensar [AC]  1.545,00
```

> IRPJ/CSLL não incidem sobre a Selic de repetição de indébito (STF Tema 962).

*🟦 Já ensinado · Base: CTN art. 165; IN RFB 2.055/2021*


#### 8.15 Crédito extemporâneo do mesmo exercício

```
D  PIS e COFINS a Recuperar [AC]  925,00
C  Recuperação de Custos / Despesas [CUS]  925,00
```

*🟦 Já ensinado · Base: Leis 10.637 e 10.833 art. 3º, § 4º*


#### 8.16 Parcelamento: adesão

```
// Consolidação
D  Tributos a Recolher (principal) [PC]  10.000,00
D  Multas de Mora sobre Tributos [DES]  2.000,00
D  Juros de Mora sobre Tributos [DES]  1.200,00
C  Parcelamentos (12 meses) [PC]  2.640,00
C  Parcelamentos (LP) [PNC]  10.560,00
```

> 60 parcelas de 220. Multa e juros já deveriam estar provisionados por competência; os de anos anteriores, se omitidos, são ajuste de exercícios anteriores.

*🟩 Pesquisado agora · Base: CPC 25; NBC TG 26*


#### 8.17 Parcelamento: parcela com Selic

```
// Parcela
D  Parcelamentos (12 meses) [PC]  220,00
D  Juros Selic sobre Parcelamentos [DES]  11,00
C  Bancos Conta Movimento [AC]  231,00
// Reclassificação mensal
D  Parcelamentos (LP) [PNC]  220,00
C  Parcelamentos (12 meses) [PC]  220,00
```

*🟩 Pesquisado agora · Base: Legislação do parcelamento*


#### 8.18 Transação ou anistia com redução

```
D  Parcelamentos [PC/PNC]  3.000,00
C  Reversão de Multas e Juros - Transação [REC]  3.000,00
```

*⬜ Complementado · Base: Lei 13.988/2020*


#### 8.19 Rescisão do parcelamento

```
D  Parcelamentos [PC/PNC]  8.000,00
D  Multas e Juros Restabelecidos [DES]  500,00
C  Tributos a Recolher [PC]  8.500,00
```

*⬜ Complementado · Base: Legislação do parcelamento*


---

## 9. Folha de pagamento e pessoal


### Folha mensal


#### 9.01 Salários e verbas (horas extras, DSR, adicionais, comissões)

```
D  Salários / Horas Extras / DSR / Adicionais / Comissões [DES/CUS]  10.000,00
C  Salários a Pagar [PC]  10.000,00
```

> Uma conta por natureza. Pessoal da fábrica ou do serviço vai para custo.

*🟦 Já ensinado · Base: CLT art. 457 a 459; competência*


#### 9.02 INSS do empregado

```
D  Salários a Pagar [PC]  900,00
C  INSS a Recolher [PC]  900,00
```

> Não é despesa da empresa.

*🟦 Já ensinado · Base: Lei 8.212/1991; Portaria MPS/MF 13/2026*


#### 9.03 IRRF do empregado

```
D  Salários a Pagar [PC]  350,00
C  IRRF a Recolher [PC]  350,00
```

*🟦 Já ensinado · Base: RIR/2018; Lei 15.270/2025*


#### 9.04 Adiantamento salarial (vale)

```
// Pagamento
D  Adiantamentos de Salários [AC]  4.000,00
C  Bancos Conta Movimento [AC]  4.000,00
// Desconto na folha
D  Salários a Pagar [PC]  4.000,00
C  Adiantamentos de Salários [AC]  4.000,00
```

*🟦 Já ensinado · Base: CLT art. 462*


#### 9.05 Faltas e atrasos

```
D  Salários a Pagar [PC]  200,00
C  Salários [DES/CUS]  200,00
```

*🟦 Já ensinado · Base: CLT art. 462; Lei 605/1949*


#### 9.06 Pagamento do líquido

```
D  Salários a Pagar [PC]  4.550,00
C  Bancos Conta Movimento [AC]  4.550,00
```

> 10.000 - 900 - 350 - 4.000 - 200 = 4.550: a conta Salários a Pagar zera.

*🟦 Já ensinado · Base: CLT art. 459*


#### 9.07 Encargos patronais

```
// INSS 20%, RAT 2%, Terceiros 5,8% e FGTS 8% sobre 10.000
D  INSS Patronal [DES/CUS]  2.000,00
D  RAT/FAP [DES/CUS]  200,00
D  Contribuições a Terceiros [DES/CUS]  580,00
D  FGTS [DES/CUS]  800,00
C  INSS a Recolher [PC]  2.780,00
C  FGTS a Recolher [PC]  800,00
```

> Simples Nacional: só FGTS; no Anexo IV também há patronal e RAT, sem Terceiros.

*🟦 Já ensinado · Base: Lei 8.212/1991 art. 22; Lei 8.036/1990*


#### 9.08 Recolhimento de INSS, IRRF e FGTS

```
D  INSS a Recolher [PC]  3.680,00
D  IRRF a Recolher [PC]  350,00
D  FGTS a Recolher [PC]  800,00
C  Bancos Conta Movimento [AC]  4.830,00
```

*🟦 Já ensinado · Base: DCTFWeb; FGTS Digital (dia 20, Pix)*


#### 9.09 Pensão alimentícia

```
// Desconto
D  Salários a Pagar [PC]  600,00
C  Pensão Alimentícia a Pagar [PC]  600,00
// Repasse
D  Pensão Alimentícia a Pagar [PC]  600,00
C  Bancos Conta Movimento [AC]  600,00
```

*🟦 Já ensinado · Base: CPC/2015 art. 529*


#### 9.10 Consignado / Crédito do Trabalhador

```
// Desconto
D  Salários a Pagar [PC]  500,00
C  Empréstimo Consignado a Repassar [PC]  500,00
// Repasse
D  Empréstimo Consignado a Repassar [PC]  500,00
C  Bancos Conta Movimento [AC]  500,00
```

*🟦 Já ensinado · Base: Lei 10.820/2003; Portaria MTE 506/2026*


#### 9.11 Contribuição sindical ou assistencial

```
D  Salários a Pagar [PC]  80,00
C  Contribuições Sindicais a Recolher [PC]  80,00
```

*🟦 Já ensinado · Base: CLT art. 578 a 579*


#### 9.12 Arredondamento (troco do mês)

```
// No mês
D  Arredondamento a Descontar de Empregados [AC]  0,40
C  Salários a Pagar [PC]  0,40
// Mês seguinte
D  Salários a Pagar [PC]  0,40
C  Arredondamento a Descontar de Empregados [AC]  0,40
```

> Sua skill usa despesa nos dois lados; o efeito final é igual, mas em ativo o resultado do mês não oscila.

*🟦 Já ensinado · Base: Seu material de folha*


#### 9.13 Salário-maternidade

```
// Folha
D  Salário-Maternidade a Recuperar [AC]  3.000,00
C  Salários a Pagar [PC]  3.000,00
// Compensação
D  INSS a Recolher [PC]  3.000,00
C  Salário-Maternidade a Recuperar [AC]  3.000,00
```

> FGTS continua devido.

*🟦 Já ensinado · Base: Lei 8.213/1991 art. 71 a 73*


#### 9.14 Salário-família

```
D  INSS a Recolher (ou a Recuperar) [PC]  65,00
C  Salários a Pagar [PC]  65,00
```

*🟦 Já ensinado · Base: Lei 8.213/1991 art. 65 a 70*


#### 9.15 Auxílio-doença: primeiros 15 dias

```
D  Salários - Afastamentos até 15 dias [DES/CUS]  1.500,00
C  Salários a Pagar [PC]  1.500,00
```

> Sem INSS patronal (STJ Tema 738); do 16º dia em diante o INSS paga direto.

*⬜ Complementado · Base: Lei 8.213/1991 art. 60, § 3º*


#### 9.16 Banco de horas

```
// Saldo a favor do empregado
D  Horas Extras - Banco de Horas [DES/CUS]  700,00
C  Banco de Horas a Pagar [PC]  700,00
// Compensação com folga
D  Banco de Horas a Pagar [PC]  700,00
C  Salários [DES/CUS]  700,00
```

*⬜ Complementado · Base: CPC 33; CLT art. 59*


### Benefícios


#### 9.17 Vale-transporte

```
// Compra
D  Vale-Transporte a Distribuir [AC]  900,00
C  Bancos Conta Movimento [AC]  900,00
// Consumo
D  Vale-Transporte [DES/CUS]  900,00
C  Vale-Transporte a Distribuir [AC]  900,00
// Desconto de até 6%
D  Salários a Pagar [PC]  300,00
C  Vale-Transporte [DES/CUS]  300,00
```

*🟦 Já ensinado · Base: Lei 7.418/1985*


#### 9.18 Vale-refeição e alimentação (PAT)

```
// Fatura
D  Vale-Refeição / Alimentação [DES/CUS]  2.000,00
C  Benefícios a Pagar [PC]  2.000,00
// Desconto do empregado
D  Salários a Pagar [PC]  200,00
C  Vale-Refeição / Alimentação [DES/CUS]  200,00
```

*🟦 Já ensinado · Base: Lei 6.321/1976; Decreto 10.854/2021*


#### 9.19 Plano de saúde

```
// Fatura
D  Assistência Médica [DES/CUS]  3.000,00
C  Benefícios a Pagar [PC]  3.000,00
// Coparticipação
D  Salários a Pagar [PC]  400,00
C  Assistência Médica [DES/CUS]  400,00
```

*🟦 Já ensinado · Base: Lei 9.656/1998*


#### 9.20 Convênio farmácia

```
// Desconto
D  Salários a Pagar [PC]  150,00
C  Convênio Farmácia a Repassar [PC]  150,00
// Repasse
D  Convênio Farmácia a Repassar [PC]  150,00
C  Bancos Conta Movimento [AC]  150,00
```

*🟦 Já ensinado · Base: CLT art. 462*


#### 9.21 Auxílio-creche, educação e outros reembolsos

```
D  Auxílio-Creche / Educação [DES/CUS]  400,00
C  Salários a Pagar [PC]  400,00
```

*🟦 Já ensinado · Base: CLT art. 389; Lei 8.212/1991 art. 28, § 9º*


#### 9.22 Previdência complementar

```
D  Previdência Complementar - Parte Patronal [DES/CUS]  500,00
D  Salários a Pagar (parte do empregado) [PC]  300,00
C  Previdência Complementar a Recolher [PC]  800,00
```

*🟦 Já ensinado · Base: LC 109/2001*


#### 9.23 PLR

```
// Provisão
D  Participação dos Empregados nos Lucros [DES]  9.000,00
C  PLR a Pagar [PC]  9.000,00
// Pagamento com IRRF exclusivo
D  PLR a Pagar [PC]  9.000,00
C  IRRF a Recolher [PC]  58,92
C  Bancos Conta Movimento [AC]  8.941,08
```

> Valores do exemplo da sua skill. Sem INSS e FGTS se seguir a Lei 10.101.

*🟦 Já ensinado · Base: Lei 10.101/2000*


#### 9.24 Uniforme e EPI

```
D  Uniformes e EPIs [DES/CUS]  600,00
C  Fornecedores [PC]  600,00
```

*⬜ Complementado · Base: NR-6; NBC TG 16*


#### 9.25 Cesta de Natal

```
D  Cestas de Natal a Empregados [DES]  1.500,00
C  Fornecedores [PC]  1.500,00
```

*⬜ Complementado · Base: Lei 9.249/1995 art. 13, § 1º*


### Férias e 13º


#### 9.26 Férias: apropriação mensal

```
// 1/12 de férias + 1/3 e encargos (exemplo da sua skill)
D  Férias e 1/3 [DES/CUS]  1.000,00
D  Encargos sobre Férias [DES/CUS]  362,00
C  Férias a Pagar [PC]  1.000,00
C  Encargos sobre Férias a Pagar [PC]  362,00
```

*🟦 Já ensinado · Base: CPC 25; CLT art. 129 a 153*


#### 9.27 Férias: pagamento e baixa no mês do gozo

```
// Pagamento antecipado, líquido
D  Adiantamento de Férias [AC]  8.500,00
C  Bancos Conta Movimento [AC]  8.500,00
// Folha: baixa da provisão
D  Férias a Pagar [PC]  12.000,00
C  Salários a Pagar [PC]  12.000,00
// Descontos e baixa do adiantamento
D  Salários a Pagar [PC]  12.000,00
C  INSS a Recolher [PC]  1.500,00
C  IRRF a Recolher [PC]  2.000,00
C  Adiantamento de Férias [AC]  8.500,00
// Encargos devidos
D  Encargos sobre Férias a Pagar [PC]  4.344,00
C  INSS a Recolher [PC]  3.384,00
C  FGTS a Recolher [PC]  960,00
```

*🟦 Já ensinado · Base: CLT art. 145*


#### 9.28 Ajuste da provisão à folha

```
// Provisão maior que o relatório
D  Férias a Pagar [PC]  700,00
C  Férias e 1/3 [DES/CUS]  700,00
// Provisão menor
D  Férias e 1/3 [DES/CUS]  300,00
C  Férias a Pagar [PC]  300,00
```

*🟦 Já ensinado · Base: R14 da sua skill*


#### 9.29 13º: apropriação mensal

```
D  13º Salário [DES/CUS]  1.000,00
D  Encargos sobre 13º [DES/CUS]  358,00
C  13º Salário a Pagar [PC]  1.000,00
C  Encargos sobre 13º a Pagar [PC]  358,00
```

*🟦 Já ensinado · Base: Lei 4.090/1962; CPC 25*


#### 9.30 13º: 1ª parcela

```
// Pagamento
D  Adiantamento de 13º Salário [AC]  6.000,00
C  Bancos Conta Movimento [AC]  6.000,00
// FGTS da parcela
D  Encargos sobre 13º a Pagar [PC]  480,00
C  FGTS a Recolher [PC]  480,00
```

*🟦 Já ensinado · Base: Lei 4.749/1965*


#### 9.31 13º: 2ª parcela

```
// Baixa da provisão
D  13º Salário a Pagar [PC]  12.000,00
C  Salários a Pagar [PC]  12.000,00
// Descontos, adiantamento e líquido
D  Salários a Pagar [PC]  12.000,00
C  INSS a Recolher [PC]  988,09
C  IRRF a Recolher [PC]  1.800,00
C  Adiantamento de 13º Salário [AC]  6.000,00
C  Bancos Conta Movimento [AC]  3.211,91
// Encargos restantes
D  Encargos sobre 13º a Pagar [PC]  3.816,00
C  INSS a Recolher [PC]  3.336,00
C  FGTS a Recolher [PC]  480,00
```

*🟦 Já ensinado · Base: Lei 4.749/1965*


### Rescisão, pró-labore e outros


#### 9.32 Rescisão com férias e 13º já provisionados

```
// Verbas
D  Salários (saldo) [DES/CUS]  2.000,00
D  Aviso Prévio Indenizado [DES/CUS]  3.000,00
D  13º Salário a Pagar [PC]  2.500,00
D  Férias a Pagar [PC]  4.000,00
C  Rescisões a Pagar [PC]  11.500,00
// Descontos
D  Rescisões a Pagar [PC]  500,00
C  INSS e IRRF a Recolher [PC]  500,00
// Multa de 40% do FGTS e FGTS rescisório
D  Multa Rescisória do FGTS [DES/CUS]  3.200,00
D  FGTS [DES/CUS]  400,00
C  FGTS a Recolher [PC]  3.600,00
// Pagamento em até 10 dias
D  Rescisões a Pagar [PC]  11.000,00
C  Bancos Conta Movimento [AC]  11.000,00
```

> ✏️ Sua skill debita férias e 13º em despesa na rescisão. Se já havia provisão, isso duplica a despesa: baixe o passivo e leve ao resultado só a diferença. Aviso indenizado: tem FGTS (Súmula 305 do TST), sem INSS (STJ Tema 478).

*🟦 Já ensinado · Base: CLT art. 477; CPC 25*


#### 9.33 Rescisão com conta transitória

```
// Pagamento
D  Rescisões Pagas (transitória) [AC]  11.000,00
C  Bancos Conta Movimento [AC]  11.000,00
// Verbas brutas
D  Salários e Aviso Prévio [DES/CUS]  5.000,00
D  Férias e 13º a Pagar [PC]  6.500,00
C  Rescisões Pagas (transitória) [AC]  11.500,00
// Descontos
D  Rescisões Pagas (transitória) [AC]  500,00
C  INSS e IRRF a Recolher [PC]  500,00
```

*🟦 Já ensinado · Base: Método da sua skill*


#### 9.34 Pró-labore

```
// Folha
D  Pró-Labore [DES]  8.000,00
C  INSS a Recolher (11%) [PC]  880,00
C  IRRF a Recolher [PC]  1.050,00
C  Pró-Labore a Pagar [PC]  6.070,00
// Patronal de 20% (fora do Simples, exceto Anexo IV)
D  INSS Patronal sobre Pró-Labore [DES]  1.600,00
C  INSS a Recolher [PC]  1.600,00
// Pagamento
D  Pró-Labore a Pagar [PC]  6.070,00
C  Bancos Conta Movimento [AC]  6.070,00
```

> IRRF hipotético; calcular com a tabela e o redutor de 2026. INSS limitado ao teto.

*🟦 Já ensinado · Base: Lei 8.212/1991 art. 21, 22 e 28*


#### 9.35 Estagiário

```
D  Bolsa-Auxílio de Estagiários [DES/CUS]  1.200,00
C  Bolsas a Pagar [PC]  1.200,00
```

> Sem INSS e FGTS; IRRF pela tabela. Seguro obrigatório em Seguros.

*⬜ Complementado · Base: Lei 11.788/2008*


#### 9.36 Diárias repassadas a sindicato (avulsos)

```
// Provisão
D  Mão de Obra Avulsa [DES/CUS]  2.000,00
C  Sindicato a Repassar [PC]  2.000,00
// Encargos
D  INSS e FGTS sobre Avulsos [DES/CUS]  716,00
C  INSS e FGTS a Recolher [PC]  716,00
```

*🟦 Já ensinado · Base: Lei 12.023/2009*


#### 9.37 Abono do PIS pago via empresa

```
// Recebimento
D  Bancos Conta Movimento [AC]  1.621,00
C  Abono do PIS a Repassar [PC]  1.621,00
// Repasse
D  Abono do PIS a Repassar [PC]  1.621,00
C  Bancos Conta Movimento [AC]  1.621,00
```

> Lançamento histórico: hoje o abono é pago direto pela Caixa e pelo Banco do Brasil.

*🟦 Já ensinado · Base: Convênio com o banco*


#### 9.38 Reclamatória trabalhista com acordo

```
// Com provisão de 10.000 e acordo de 12.000
D  Provisão para Contingências Trabalhistas [PNC]  10.000,00
D  Indenizações Trabalhistas [DES]  2.000,00
C  Acordos Trabalhistas a Pagar [PC]  12.000,00
```

*⬜ Complementado · Base: CPC 25; Lei 8.212/1991 art. 43*


---

## 10. Reforma tributária: IBS e CBS


### Ano de teste (2026)


#### 10.01 Opção A: reconhecer o débito e a dispensa

```
// Destaque na nota (CBS 0,9% e IBS 0,1% sobre 10.000)
D  IBS/CBS - Valores Dispensados (transitória) [AC]  100,00
C  CBS a Recolher [PC]  90,00
C  IBS a Recolher [PC]  10,00
// Cumpridas as obrigações acessórias
D  CBS a Recolher [PC]  90,00
D  IBS a Recolher [PC]  10,00
C  IBS/CBS - Valores Dispensados (transitória) [AC]  100,00
```

> A OT não traz modelo numérico; a conta transitória é proposta minha.

*🟩 Pesquisado agora · Base: OT CFC 01/2026, itens 27 a 30 (não vinculante)*


#### 10.02 Opção B: só controle extracontábil

```
D  IBS/CBS Apurados em Teste [COMP]  100,00
C  IBS/CBS em Teste - Contrapartida [COMP]  100,00
```

> As duas correntes são aceitas pelo CFC. Escolha uma por empresa, documente e divulgue em nota. Optante do Simples: nada a reconhecer em 2026 (OT 04/2026, item 20).

*🟩 Pesquisado agora · Base: OT CFC 01/2026, itens 29 e 30*


#### 10.03 Se houver recolhimento em 2026

```
// Recolhimento
D  IBS/CBS a Compensar com PIS/COFINS [AC]  100,00
C  Bancos Conta Movimento [AC]  100,00
// Compensação
D  PIS e COFINS a Recolher [PC]  100,00
C  IBS/CBS a Compensar com PIS/COFINS [AC]  100,00
```

*🟩 Pesquisado agora · Base: LC 214/2025 art. 348*


### Regime regular (a partir de 2027)


#### 10.04 Venda com IBS/CBS por fora

```
// Venda de 20.000, alíquotas hipotéticas
D  Clientes [AC]  22.000,00
C  Receita de Vendas / Serviços [REC]  20.000,00
C  CBS a Recolher [PC]  1.700,00
C  IBS a Recolher [PC]  300,00
```

> IBS e CBS não entram na receita bruta nem como dedução. Em 2027 a CBS substitui PIS e COFINS; ICMS e ISS seguem até o fim da transição (2032).

*🟩 Pesquisado agora · Base: OT CFC 01/2026, itens 4 a 8*


#### 10.05 Compra com crédito

```
D  Estoque / Despesa / Imobilizado [AC]  8.000,00
D  CBS a Recuperar (ou Crédito a Apropriar) [AC]  680,00
D  IBS a Recuperar (ou Crédito a Apropriar) [AC]  120,00
C  Fornecedores [PC]  8.800,00
```

> Use "Crédito a Apropriar" enquanto o direito depender da extinção do débito pelo fornecedor.

*🟩 Pesquisado agora · Base: OT CFC 01/2026, itens 9 a 15*


#### 10.06 Compra sem direito a crédito

```
D  Estoque / Despesa (com IBS e CBS) [AC/DES]  8.800,00
C  Fornecedores [PC]  8.800,00
```

*🟩 Pesquisado agora · Base: OT CFC 01/2026, item 12*


#### 10.07 Split payment no recebimento

```
D  Bancos Conta Movimento [AC]  20.000,00
D  CBS a Recolher [PC]  1.700,00
D  IBS a Recolher [PC]  300,00
C  Clientes [AC]  22.000,00
```

> O recolhimento pelo adquirente segue a mesma lógica.

*🟩 Pesquisado agora · Base: OT CFC 01/2026, item 22*


#### 10.08 Apuração mensal

```
// Compensação
D  CBS a Recolher [PC]  680,00
D  IBS a Recolher [PC]  120,00
C  CBS a Recuperar [AC]  680,00
C  IBS a Recuperar [AC]  120,00
// Pagamento do saldo
D  CBS a Recolher [PC]  1.020,00
D  IBS a Recolher [PC]  180,00
C  Bancos Conta Movimento [AC]  1.200,00
```

*🟩 Pesquisado agora · Base: OT CFC 01/2026, itens 18 a 21*


#### 10.09 Devolução de venda

```
D  Devoluções de Vendas [DED]  2.000,00
D  CBS a Recolher [PC]  170,00
D  IBS a Recolher [PC]  30,00
C  Clientes [AC]  2.200,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, item 14*


### Simples Nacional (a partir de 2027)


#### 10.10 Regime único: venda

```
// Receita pelo total, com IBS/CBS dentro
D  Clientes [AC]  5.000,00
C  Receita Bruta de Vendas [REC]  5.000,00
// DAS
D  (-) Simples Nacional [DED]  400,00
C  Simples Nacional a Recolher [PC]  400,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, itens 5 a 7*


#### 10.11 Regime único: valor recolhido por terceiro

```
// Recebimento com segregação
D  Bancos Conta Movimento [AC]  4.850,00
D  IBS/CBS Recolhidos por Terceiros a Compensar [AC]  150,00
C  Clientes [AC]  5.000,00
// Abatimento no DAS
D  Simples Nacional a Recolher [PC]  400,00
C  IBS/CBS Recolhidos por Terceiros a Compensar [AC]  150,00
C  Bancos Conta Movimento [AC]  250,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, item 8*


#### 10.12 Regime único: compra

```
D  Estoque de Mercadorias (com IBS e CBS) [AC]  2.200,00
C  Fornecedores [PC]  2.200,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, item 12*


#### 10.13 Optante com IBS/CBS no regime regular

```
// Venda
D  Clientes [AC]  5.500,00
C  Receita Bruta de Vendas [REC]  5.000,00
C  CBS e IBS a Recolher [PC]  500,00
// DAS sem a parcela de IBS/CBS
D  (-) Simples Nacional [DED]  250,00
C  Simples Nacional a Recolher [PC]  250,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, itens 10 e 13*


#### 10.14 Volta ao regime único com crédito perdido

```
D  Perda com Tributos a Recuperar [DES]  300,00
C  CBS e IBS a Recuperar [AC]  300,00
```

*🟩 Pesquisado agora · Base: OT CFC 04/2026, item 17*


---

## 11. Operações especiais e setores


### Comércio exterior


#### 11.01 Importação para revenda: Lucro Real (3.102)

```
// Valor aduaneiro 50.000, II 6.000, despesas aduaneiras 2.000
D  Importações em Andamento [AC]  58.000,00
D  ICMS a Recuperar [AC]  13.000,00
D  PIS a Recuperar [AC]  1.050,00
D  COFINS a Recuperar [AC]  4.825,00
C  Fornecedores no Exterior [PC]  50.000,00
C  Bancos Conta Movimento (tributos e despesas) [AC]  26.875,00
// Chegada ao estoque
D  Estoque de Mercadorias [AC]  58.000,00
C  Importações em Andamento [AC]  58.000,00
```

> Presumido: PIS/COFINS-Importação no custo. Simples: tudo no custo. Fornecedor: taxa de câmbio da data da transação; diferença até o pagamento é variação cambial.

*🟦 Já ensinado · Base: CPC 16; CPC 02; Lei 10.865/2004 art. 15*


#### 11.02 Adiantamento em importação

```
D  Adiantamento a Fornecedores no Exterior [AC]  20.000,00
C  Bancos Conta Movimento [AC]  20.000,00
```

> Item não monetário: não sofre variação cambial.

*⬜ Complementado · Base: ICPC 21*


#### 11.03 ACC / ACE

```
// Liberação
D  Bancos Conta Movimento [AC]  50.000,00
C  Adiantamento sobre Contrato de Câmbio [PC]  50.000,00
// Liquidação pelo importador
D  Adiantamento sobre Contrato de Câmbio [PC]  50.000,00
C  Clientes no Exterior [AC]  50.000,00
```

*⬜ Complementado · Base: CPC 48; CPC 02*


#### 11.04 Drawback suspensão

```
D  Tributos Suspensos - Drawback [COMP]  8.000,00
C  Responsabilidade por Drawback [COMP]  8.000,00
```

*⬜ Complementado · Base: Lei 11.945/2009*


#### 11.05 Back to back

```
// Venda no exterior e compra no exterior, sem trânsito no Brasil
D  Clientes no Exterior [AC]  30.000,00
C  Receita de Operações Back to Back [REC]  30.000,00
D  Custo de Operações Back to Back [CUS]  24.000,00
C  Fornecedores no Exterior [PC]  24.000,00
```

*⬜ Complementado · Base: CPC 47*


### Subvenções e incentivos


#### 11.06 Subvenção para investimento

```
// Benefício de ICMS reconhecido
D  ICMS a Recolher [PC]  10.000,00
C  Receita de Subvenções [REC]  10.000,00
// Crédito fiscal de IRPJ de 25%, após habilitação
D  Crédito Fiscal de Subvenção a Compensar [AC]  2.500,00
C  Receita de Crédito Fiscal de Subvenção [REC]  2.500,00
```

> Crédito só para empresa habilitada e receitas elegíveis; receita de subvenção tributada desde 2024 conforme a lei.

*🟦 Já ensinado · Base: CPC 07; Lei 14.789/2023*


#### 11.07 Subvenção para compra de ativo

```
// Recebimento
D  Bancos Conta Movimento [AC]  60.000,00
C  Receita Diferida de Subvenção [PNC]  60.000,00
// Apropriação junto com a depreciação
D  Receita Diferida de Subvenção [PNC]  500,00
C  Receita de Subvenções [REC]  500,00
```

*⬜ Complementado · Base: CPC 07 itens 24 a 28*


### Construção e imóveis


#### 11.08 Incorporação imobiliária: custos

```
D  Imóveis em Construção [AC]  100.000,00
C  Fornecedores / Terreno a Pagar [PC]  100.000,00
```

*⬜ Complementado · Base: CPC 16; OCPC 04*


#### 11.09 Incorporação: venda na planta com avanço de obra

```
// Receita (contrato de 300.000, obra em 20%)
D  Clientes por Incorporação [AC/ANC]  60.000,00
C  Receita de Incorporação [REC]  60.000,00
// Custo proporcional
D  Custo dos Imóveis Vendidos [CUS]  40.000,00
C  Imóveis em Construção [AC]  40.000,00
// RET de 4% sobre recebimento de 50.000
D  RET sobre Receitas [DED]  2.000,00
C  RET a Recolher [PC]  2.000,00
```

*⬜ Complementado · Base: CPC 47; Ofício CVM/SNC/SEP 02/2018*


#### 11.10 Distrato

```
// Estorno da receita
D  Distratos [DED]  60.000,00
C  Clientes por Incorporação [AC/ANC]  10.000,00
C  Valores a Restituir por Distrato [PC]  37.500,00
C  Multa por Distrato (retenção de 25% de 50.000) [REC]  12.500,00
// Retorno do imóvel
D  Imóveis em Construção [AC]  40.000,00
C  Custo dos Imóveis Vendidos [CUS]  40.000,00
```

*⬜ Complementado · Base: CPC 47; Lei 13.786/2018*


#### 11.11 Compra e venda de imóvel do estoque

```
// Venda
D  Bancos Conta Movimento [AC]  400.000,00
C  Receita de Venda de Imóveis [REC]  400.000,00
// Custo
D  Custo dos Imóveis Vendidos [CUS]  300.000,00
C  Imóveis Destinados à Venda [AC]  300.000,00
```

*⬜ Complementado · Base: NBC TG 16*


#### 11.12 Construtora por empreitada com retenção contratual

```
D  Clientes [AC]  95.000,00
D  Retenções Contratuais a Receber [ANC]  5.000,00
C  Receita de Obras [REC]  100.000,00
```

*⬜ Complementado · Base: CPC 47*


### Agronegócio


#### 11.13 Ativo biológico: gastos e valor justo

```
// Gastos de cultivo
D  Ativo Biológico - Lavoura em Formação [AC]  30.000,00
C  Estoque de Insumos / Caixa [AC]  30.000,00
// Ajuste a valor justo
D  Ativo Biológico - Ajuste a Valor Justo [AC]  12.000,00
C  Ganho de Valor Justo de Ativo Biológico [REC]  12.000,00
// Colheita
D  Estoque de Produtos Agrícolas [AC]  42.000,00
C  Ativo Biológico [AC]  42.000,00
```

*⬜ Complementado · Base: CPC 29*


#### 11.14 Planta portadora

```
D  Imobilizado - Plantas Portadoras [ANC]  50.000,00
C  Fornecedores [PC]  50.000,00
```

*⬜ Complementado · Base: CPC 27; CPC 29*


#### 11.15 Funrural retido na compra de produtor PF

```
D  Estoque de Matérias-Primas [AC]  10.000,00
C  Funrural a Recolher [PC]  163,00
C  Produtores Rurais a Pagar [PC]  9.837,00
```

> 1,63% considera a alíquota anterior de 1,5% com a majoração da LC 224/2025 (desde abril/2026). Confirmar a vigente na data da compra.

*⬜ Complementado · Base: Lei 8.212/1991 art. 25 e 30*


### Terceiro setor e cooperativas


#### 11.16 Doação sem restrição

```
D  Bancos Conta Movimento [AC]  5.000,00
C  Receita de Doações [REC]  5.000,00
```

*⬜ Complementado · Base: ITG 2002 (R1)*


#### 11.17 Convênio ou doação com restrição

```
// Recebimento
D  Bancos Vinculados - Projeto X [AC]  40.000,00
C  Recursos de Convênios a Aplicar [PC]  40.000,00
// Execução
D  Despesas do Projeto X [DES]  8.000,00
C  Bancos Vinculados - Projeto X [AC]  8.000,00
D  Recursos de Convênios a Aplicar [PC]  8.000,00
C  Receita de Convênios [REC]  8.000,00
```

*⬜ Complementado · Base: ITG 2002 (R1); CPC 07*


#### 11.18 Trabalho voluntário

```
D  Trabalho Voluntário [DES]  1.000,00
C  Receita de Trabalho Voluntário [REC]  1.000,00
```

*⬜ Complementado · Base: ITG 2002 (R1) item 19*


#### 11.19 Gratuidades e isenção usufruída

```
// Gratuidade concedida
D  Gratuidades Concedidas [DED]  3.000,00
C  Receita Bruta de Serviços [REC]  3.000,00
// Contribuição patronal que seria devida
D  INSS Patronal - Isenção Usufruída [DES]  2.000,00
C  Isenção Usufruída - INSS Patronal [REC]  2.000,00
```

*⬜ Complementado · Base: ITG 2002 (R1); LC 187/2021*


#### 11.20 Superávit do exercício

```
D  Apuração do Superávit/Déficit [ARE]  10.000,00
C  Superávit do Exercício / Patrimônio Social [PL]  10.000,00
```

*⬜ Complementado · Base: ITG 2002 (R1)*


#### 11.21 Cooperativa: sobras

```
D  Sobras à Disposição da Assembleia [PL]  10.000,00
C  Reserva Legal (mínimo de 10%) [PL]  1.000,00
C  FATES (mínimo de 5%) [PL]  500,00
C  Sobras a Distribuir aos Cooperados [PC]  8.500,00
```

> O FATES pode ficar no PL ou no passivo conforme a norma: conferir a ITG 2004.

*⬜ Complementado · Base: Lei 5.764/1971 art. 28; ITG 2004*


### Outras


#### 11.22 SCP: aporte do participante

```
// No ostensivo (livro da SCP)
D  Bancos - SCP [AC]  50.000,00
C  Fundo Social da SCP - Participante [PL]  50.000,00
// No participante
D  Investimento em SCP [ANC]  50.000,00
C  Bancos Conta Movimento [AC]  50.000,00
```

*⬜ Complementado · Base: CC art. 991 a 996*


#### 11.23 Consumo de peças de reposição

```
D  Manutenção - Peças [DES/CUS]  700,00
C  Estoque de Peças de Reposição [AC]  700,00
```

*⬜ Complementado · Base: CPC 16; CPC 27 item 8*


#### 11.24 Operação entre matriz e filial com contabilidade descentralizada

```
// Matriz envia dinheiro
D  Filial Conta Corrente [AC]  10.000,00
C  Bancos Conta Movimento - Matriz [AC]  10.000,00
// Filial recebe
D  Bancos Conta Movimento - Filial [AC]  10.000,00
C  Matriz Conta Corrente [PC]  10.000,00
```

> As contas recíprocas se eliminam no balanço consolidado da empresa.

*⬜ Complementado · Base: ITG 2000 (R1) itens 20 a 25*


#### 11.25 Abertura do exercício: saldos iniciais na troca de contador

```
D  Contas do Ativo [AC/ANC]  500.000,00
C  Contas do Passivo [PC/PNC]  200.000,00
C  Contas do Patrimônio Líquido [PL]  300.000,00
```

> Usar o balanço assinado do exercício anterior, conta a conta, contra "Implantação de Saldos".

*🟦 Já ensinado · Base: ITG 2000 (R1)*

---

## Correções em relação ao material anterior

Ao consolidar, encontrei pontos errados ou vencidos no que já estava registrado nas skills, no guia de CFOP e no curso de Lucro Real. Neste arquivo já estão corrigidos; **os originais continuam como estavam**.

| # | Onde estava | O que dizia | Como fica |
|---|---|---|---|
| 1 | Curso de Lucro Real e skill `contadora-tributaria` | JCP não é dedutível na CSLL | É dedutível, dentro dos limites. O § 10 do art. 9º da Lei 9.249/1995, que mandava adicionar, foi revogado pela Lei 9.430/1996, e a RFB só manda adicionar o excesso ao limite |
| 2 | Curso de Lucro Real e skill | IRRF de 15% sobre JCP | 17,5% desde 2026 (LC 224/2025) |
| 3 | Documento da clínica | Dúvida se os 10% sobre dividendos incidem só no excedente | Incidem sobre o **total** pago no mês, quando passa de R$ 50 mil |
| 4 | Guia de CFOP | Crédito de PIS/COFINS sobre o valor cheio da compra | Base **sem o ICMS** (Lei 14.592/2023; STJ Tema 1364) |
| 5 | Guia de CFOP | 1.152 = material para serviço | 1.152 é transferência para comercialização. Material para serviço: 1.128 (ISS) ou 1.126 (ICMS) |
| 6 | Guia de CFOP | 1.933 = serviço de comunicação | 1.933 é serviço tributado pelo ISS. Comunicação fica no grupo 1.300 |
| 7 | Guia de CFOP | 5.924 = remessa para conserto | Conserto é 5.915, com retorno 1.916 |
| 8 | Guia de CFOP | Energia administrativa sem crédito de PIS/COFINS | A lei fala em energia consumida nos estabelecimentos da empresa, sem limitar à produção |
| 9 | Guia de CFOP | Cita IN RFB 1.911/2019 e Resolução CGSN 94/2011 | Substituídas pela IN RFB 2.121/2022 e pela Resolução CGSN 140/2018 |
| 10 | Skill de folha, rescisão | Debita férias e 13º em despesa | Se já provisionados, baixar o passivo; senão a despesa duplica |
| 11 | Skill tributária, retenções | IRRF de 15% em aluguel pago a PF | Tabela progressiva mensal |
| 12 | Roteiro de Open Finance | DAS no extrato = D despesa / C DAS a Pagar | Esse é o lançamento da apuração. No extrato: D DAS a Recolher / C Bancos |
| 13 | Roteiro de Open Finance | Saída não identificada = Antecipação de Lucro | Conta transitória até o sócio confirmar |

## Pontos a confirmar

- **CFOP 1.403/2.403:** o guia anterior dizia que foi extinto. Não consegui confirmar. Consulte a tabela vigente da SEFAZ do estado.
- **IBS/CBS em 2026:** o CFC admite as duas correntes e a orientação não é vinculante. Defina a política por empresa.
- **Itens 8, 9 e 11 das correções:** baseados na legislação citada, sem reabrir o texto oficial nesta rodada.
- **Alíquotas de importação, Funrural, CPRB e presunção (LC 224/2025):** mudam no tempo; conferir na data do fato.
- **AFAC e perdão de dívida de sócio:** a classificação fiscal pode divergir da contábil.
- **Regra do escritório para nota não recebida:** seu material dizia "2023 e 2024: lançar em Caixa; de 2025 em diante: não lançar e aguardar o cliente". Não transformei em lançamento, porque não lançar um débito que existe no extrato deixa o banco sem conciliar. A alternativa está em 6.09.

## Rotina de fechamento

1. Conciliar bancos, aplicações e cartões.
2. Zerar contas transitórias (a identificar, a regularizar).
3. Apropriar serviço prestado e não faturado (3.03).
4. Fechar estoque e CMV (2.22).
5. Lançar folha, encargos e provisões, e bater com o relatório da folha.
6. Lançar depreciação, amortização e despesas antecipadas.
7. Apropriar juros de empréstimos, parcelamentos e aplicações.
8. Reclassificar longo para curto prazo.
9. Apurar ICMS, IPI, ISS, PIS, COFINS e Simples.
10. Rever perdas estimadas e contingências.
11. Provisionar IRPJ e CSLL.
12. Conferir balancete: saldos invertidos, contas de sócios e débito = crédito.

## Fontes

**Seu material**
- Skills: `analista-contabil`, `contabilizacao-folha-pagamento`, `calculo-folha-pagamento`, `contadora-tributaria`
- Conversas: despesa sem nota, fatura de cartão, Lucro Real, provisão de IRPJ/CSLL, DMPL, CFOPs, lançamentos da clínica, ferramentas do escritório
- Enciclopédia de Lançamentos Contábeis (Garcia e Mendes, 2019) e Manual de Lançamentos (S. Ramalho), do seu Drive: usados **só como lista de temas** para achar lacunas; nenhum texto foi copiado

**Pesquisa na internet (23/12/2026)**
- [CFC, Orientação Técnica 01/2026: IBS e CBS](https://cfc.org.br/wp-content/uploads/2026/07/CFC_Orientacao_Tecnica.pdf)
- [CFC, Orientação Técnica 04/2026: micro e pequenas entidades](https://cfc.org.br/wp-content/uploads/2026/12/OT_04-2026_micro_e_pequenas_entidades.pdf)
- [CFC, Perguntas Frequentes: retirada de sócio](https://cfc.org.br/tecnica/perguntas-frequentes/retirada-de-socio-da-sociedade/)
- [RFB, Perguntas e Respostas sobre lucros e dividendos](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirf/manual_padrao_rfb_per_tributacao_cotin_v-19-12-2025.pdf)
- [RFB, Perguntas e Respostas PJ: CSLL](https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/ecf/perguntas-e-respostas-pessoa-juridica-2021-arquivos/capitulo-xvi-csll-2021.pdf)
- [Lei 9.249/1995, com o § 10 do art. 9º revogado (Senado)](https://legis.senado.leg.br/sdleg-getter/documento?dm=3647562)
- [LC 224/2025: JCP a 17,5% (Demarest)](https://www.demarest.com.br/wp-content/uploads/2026/01/Client-Alert-LEI-COMPLEMENTAR-No-224-2025-vf2.pdf)
- [STJ Tema 1364: ICMS fora do crédito de PIS/COFINS](https://rotadajurisprudencia.com.br/?p=76394)
- [ICMS-ST e crédito de PIS/COFINS (Econet)](https://blog.econeteditora.com.br/exclusao-icms-st-base-calculo-pis-cofins/)
- [NBC TG 1002](https://www.normaslegais.com.br/legislacao/nbc-tg-1002-2021.htm)
- [Tabela CFOP (SEFAZ-PE)](https://www.sefaz.pe.gov.br/Legislacao/Tributaria/Documents/legislacao/14876/anexos/anexo9.htm)
- [AFAC no PL ou no passivo (ConJur)](https://www.conjur.com.br/?p=828472)
- [Incorporação: conta transitória (Okai)](https://okai.com.br/artigo/combinacoes-de-negocios-envolvendo-sociedades-sob-controle-comum)
- [Arrendamentos CPC 06 (R2) (CRCMG/KPMG)](https://crcmg.org.br/wp-content/uploads/2022/05/f7b0a4cdcb51d2189df3d6ebb9df69bf.pdf)
- [Fluxo de custos industriais (CRC-CE)](https://www.crc-ce.org.br/crcnovo/download/complemento%20Apostila.pdf)

> Material orientativo. Não substitui o julgamento do contador responsável nem parecer jurídico.
