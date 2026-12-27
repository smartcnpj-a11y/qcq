# Quebra-Cabeca Contabil — Partidas Dobradas

Jogo interativo em HTML/JS para treinar lancamentos contabeis por partidas dobradas com pecas de encaixe, conferencia automatica de debito e credito (D = C), busca por area/codigo/conta, avanco automatico configuravel ao acertar e persistencia local de progresso.

## O que tem no projeto

**Base completa:** 364 operacoes (525 partidas no guia de origem) divididas em 11 areas:

- Societario e PL
- Comercio
- Servicos
- Industria e custos
- Imobilizado / intangivel / investimentos
- Financeiro
- Despesas / contratos / provisoes
- Tributos sobre o lucro / Simples / parcelamentos
- Folha de pagamento e pessoal
- Reforma tributaria IBS/CBS
- Operacoes especiais e setores

## Modos de jogo

| Modo | Descricao |
|---|---|
| **Facil** (`index.html`) | Pecas coloridas (verde = D, amarelo = C) com valores visiveis nos encaixes |
| **Dificil** (`dificil.html`) | Pecas sem cor e sem valores — so o nome da conta. Sistema de 3 dicas progressivas |
| **Armadilha** (`armadilha.html`) | Quiz de auditoria: 46 cenarios com erros contabeis comuns para identificar e corrigir |

## Estrutura de arquivos

| Arquivo | Descricao |
|---|---|
| `index.html` | Modo facil — interface do quebra-cabeca com persistencia local de progresso |
| `dificil.html` | Modo dificil — sem cores, sem valores, com dicas |
| `armadilha.html` | Modo armadilha — quiz de auditoria com cenarios de erros contabeis |
| `armadilha_auditoria.json` | Base de 46 cenarios de auditoria (areas: imobilizado, folha, tributos, etc.) |
| `lancamentos.json` | Base estruturada consumida pelos modos facil e dificil |
| `md_to_json.py` | Conversor do Markdown para JSON com verificacao de equilibrio D = C |
| `.nojekyll` | Evita processamento Jekyll no GitHub Pages |

## Como usar

Acesse diretamente pelo GitHub Pages:

- **Facil:** https://smartcnpj-a11y.github.io/qcq/
- **Dificil:** https://smartcnpj-a11y.github.io/qcq/dificil.html
- **Armadilha:** https://smartcnpj-a11y.github.io/qcq/armadilha.html

Ou clone e abra localmente:

```bash
git clone https://github.com/smartcnpj-a11y/qcq.git
cd qcq
# abra index.html ou dificil.html no navegador
```

### Converter Markdown para JSON

```bash
python md_to_json.py
```

O script le `Lancamentos_Contabeis_Completo.md` e gera `lancamentos.json`, verificando automaticamente o equilibrio D = C de cada partida.

## Aviso legal e de responsabilidade

Este projeto tem finalidade exclusivamente educacional e de estudo. Os lancamentos, contas sugeridas, aliquotas ilustrativas e notas normativas nao substituem a orientacao de um contador habilitado, parecer juridico ou a analise da legislacao vigente e do plano de contas de cada entidade.

## Contribuicoes

Pull requests e novos lancamentos devem usar apenas contas genericas e casos hipoteticos, sem dados de clientes ou marcas de terceiros.
