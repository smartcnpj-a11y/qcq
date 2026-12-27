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

## Estrutura de arquivos

| Arquivo | Descricao |
|---|---|
| `index.html` | Interface do quebra-cabeca com persistencia local de progresso |
| `lancamentos.json` | Base estruturada consumida pelo jogo |
| `md_to_json.py` | Conversor do Markdown para JSON com verificacao de equilibrio D = C |
| `.nojekyll` | Evita processamento Jekyll no GitHub Pages |

## Como usar

Acesse diretamente pelo GitHub Pages:

**https://smartcnpj-a11y.github.io/qcq/**

Ou clone e abra localmente:

```bash
git clone https://github.com/smartcnpj-a11y/qcq.git
cd qcq
# abra index.html no navegador
```

### Converter Markdown para JSON

```bash
python md_to_json.py
```

O script le `Lancamentos_Contabeis_Completo.md` e gera `lancamentos.json`, verificando automaticamente o equilibrio D = C de cada partida.

## Aviso legal e de responsabilidade

Este projeto tem finalidade exclusivamente educacional e de estudo. Os lancamentos, contas sugeridas, aliquotas ilustrativas e notas normativas nao substituem a orientacao de um contador habilitado, parecer juridico ou a analise da legislacao vigente e do plano de contas de cada entidade.

## Protecoes do repositorio

- **Branch protection / rulesets:** confirme em Settings > Rules (ou Branches) se nao ha regras liberando merge automatico.
- **GitHub Actions:** evite rodar workflows que facam deploy automatico de PRs de forks sem revisao.
- **Dados do jogo:** como o `lancamentos.json` fica no repositorio, qualquer lancamento aprovado em PR passa a ser publico — mantenha a regra de usar apenas casos genericos e sem dados de clientes.

## Contribuicoes

Pull requests e novos lancamentos devem usar apenas contas genericas e casos hipoteticos, sem dados de clientes ou marcas de terceiros.
