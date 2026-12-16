# PRD — Canalização e qualidade dos dados do SMP

**Status:** aprovada para implementação e mudança do padrão em 15/12/2026,
com catálogo SMP como configuração default e reversão explícita para o legado.
Não é parecer jurídico nem valida licença individual.

**Data de referência:** 30/11/2026.

**Origem:** [seção 7 do relatório de pesquisa](research/analise-canalizacao-smp-2026.md#7-recomendações).

## 1. Problema e objetivo

A tabela de canalização do SMP e as regras de processamento não representam
todos os arranjos relevantes e podem descartar dados de origem ou inferir
frequências a partir de uma interseção apenas parcial. A classificação
operacional, por si só, não decide se uma licença é válida.

O objetivo é permitir que consumidores dos dados:

1. Identifiquem o arranjo aplicável e a origem regulatória de cada regra.
2. Diferenciem dados licenciados de origem, frequências inferidas e casos
   que precisam de análise.
3. Auditem registros descartados, ambíguos ou com sinais de qualidade sem
   perder sua rastreabilidade.
4. Avaliem mudanças de resultado antes de alterar o contrato existente.

**Contexto medido:** no snapshot citado no relatório, 790 linhas
`LIC-LIC-01` com validade de RF posterior a 30/11/2026 foram descartadas;
53 eram NR na faixa de 26 GHz. Outras 10.906 linhas FDD mantidas tinham
largura que extrapolava a cobertura da CSV. Esses números são uma linha de
base histórica, não metas nem prova da situação de licenças individuais.

## 2. Escopo e limites

O escopo compreende a extração e o processamento do **Serviço Móvel
Pessoal (SMP, código 010)**, incluindo as saídas agrupada e `full`, seus
descartes e consumidores da consolidação de estações. Abrange os arranjos
e as seis recomendações do relatório.

Não fazem parte do escopo: processar todo o SCM ou outros serviços; emitir
parecer jurídico; consultar ou validar automaticamente todas as licenças
individuais; corrigir a base da Anatel; presumir que uma frequência
regulamentada esteja autorizada para qualquer estação; nem identificar a
localização real de terminais a partir de linhas sintéticas.

O código executável em `extracao/**/*.py` é a fonte de verdade. Os notebooks
são documentação; não executar exportação que sobrescreva os módulos Python.
As histórias desta proposta estão em [`ralph/prd.json`](../ralph/prd.json);
o PRD anterior foi preservado em
[`ralph/archive/prd-full-pipeline-2026-11-30.json`](../ralph/archive/prd-full-pipeline-2026-11-30.json).

## 3. Princípios e definições

- **Dado de origem:** ocorrência extraída do Mosaico, com seus campos e
  designação de emissão; uma mesma origem pode produzir mais de uma linha.
- **Linha inferida:** frequência calculada por regra de canalização, com
  procedência explícita; não é evidência de terminal ou licença individual.
- **Arranjo:** FDD pareado, TDD, enlace suplementar ou outro caso
  explicitamente identificado. Offset só determina um par quando a regra e
  o contexto aplicáveis sustentam essa inferência.
- **Cobertura completa ou parcial:** comparação técnica do intervalo
  calculado a partir da frequência e da largura de emissão com os blocos
  representados. Essa comparação não substitui a análise do bloco autorizado.
- **Referência temporal:** data e hora usadas para avaliar vigência, com
  fuso e tratamento de datas sem horário definidos e registrados.
- **Padrão de compatibilidade:** o catálogo aprovado é o padrão após a
  aprovação registrada; `use_legacy_channels=True` restaura explicitamente
  o processamento legado. Resultados ambíguos não são corrigidos nem
  classificados como ilegais automaticamente.

## 4. Requisitos funcionais

| ID | Requisito | Recomendação |
|---|---|---:|
| RF-01 | Manter inventário de arranjos, blocos, fontes normativas, vigência, serviços e restrições, com revisão responsável. | 1 |
| RF-02 | Distinguir FDD pareado, TDD e enlaces suplementares, incluindo tratamento contextual da Banda S. | 2 |
| RF-03 | Distinguir cobertura completa, parcial, offsets mistos e ausência de correspondência sem confundir diagnóstico com validade jurídica. | 3 |
| RF-04 | Investigar frequências classificadas como uplink em estações base, preservando Tx e demais evidências disponíveis. | 4 |
| RF-05 | Avaliar status, datas e demais sinais de qualidade separadamente da canalização, com política explícita para casos ambíguos. | 5 |
| RF-06 | Preservar procedência e rastreabilidade de origem, inferências, retenções e descartes em ambos os modos. | 2, 3, 5 |
| RF-07 | Cobrir as regras e a compatibilidade com testes de regressão e comparação de resultados. | 6 |

### RF-01 — Referência normativa

Antes de publicar alterações, conferir o texto compilado da Resolução
773/2025 e o PDFF aprovado pela Resolução 789/2026; registrar data da
consulta, fonte, versão, responsável pela revisão e restrições. Atos de
requisitos técnicos, atos individuais, editais e termos de autorização
não integram a matriz geral de canalização. A consulta sobre uma
autorização específica é separada.

Priorizar 24,25–27,90 GHz, verificando os blocos e restrições; incluir na
revisão 1.427–1.518, 1.890–1.910 e 4.830–4.950 MHz. A faixa de 1,5 GHz
pode envolver TDD ou suplemento FDD; a de 4,9 GHz possui restrições
transitórias. Revisar a Banda S de 1.980–2.010/2.170–2.200 MHz pelo
serviço e aplicação, e não presumir um par terrestre apenas pelo offset.
Não preencher automaticamente a lacuna 901–905/946–950 MHz.

A representação deve possibilitar registrar limites e unidades, arranjo,
sentido do enlace quando aplicável, serviço, referência normativa, vigência
e restrições. A forma de armazenamento deve ser escolhida durante o desenho;
adicionar linhas à CSV atual sem representar as diferenças acima não basta.

### RF-02 e RF-03 — Classificação e inferência

- Distinguir FDD pareado, TDD, suplemento de enlace e casos sem informação
  suficiente. Para TDD, não criar uma segunda linha `ML` apenas por
  compartilhar a frequência; para suplemento FDD, não inventar um par.
- Avaliar o intervalo de frequência e largura contra a união dos blocos
  adjacentes aplicáveis, distinguindo cobertura completa, cobertura parcial,
  offsets incompatíveis e ausência de correspondência.
- Tratar largura nula, zero ou inválida e informações incompletas como
  situações explicitamente diagnosticadas, sem criar um par por suposição.
- Na nova política, gerar frequência FDD inferida apenas quando houver
  cobertura e par coerentes com o arranjo representado; casos parciais ou
  ambíguos devem ser encaminhados para análise. Não dividir uma emissão
  automaticamente sem decisão técnica e regulatória.
- Manter os dados originais e registrar a decisão, a regra e a versão
  consultadas. Nunca chamar o caso de licença ilegal apenas por não
  corresponder à tabela.

### RF-04 e RF-05 — Investigação e qualidade

Para ocorrências classificadas como uplink em estações base, possibilitar
comparar `FreqTxMHz`, eventual `FreqRxMHz` disponível na fonte, classe,
tipo de estação, tecnologia, serviço, ato, consignação e designação.
`FreqRxMHz` não está na projeção atual e sua qualidade precisa ser
investigada; não inverter campos nem substituir a inferência cegamente.
Quando a fonte ou a evidência não estiver disponível, registrar a limitação
e encaminhar o caso para análise.

Avaliar separadamente `Status.state`, `DataValidade` e canalização.
Identificar pelo menos `LIC-LIC-01`, `LIC-EXC-01`, status ausente ou
desconhecido e data anterior, igual, posterior ou ilegível em relação à
referência temporal. O tratamento efetivo dessas situações deve ser
aprovado; status e data não provam, isoladamente, a situação jurídica.
Até essa aprovação, não alterar silenciosamente o filtro Mongo ou o
conteúdo das saídas existentes.

### RF-06 — Auditoria e procedência

Para cada ocorrência elegível após a extração e a separação de designações,
permitir rastrear sua origem, agrupamento quando houver, diagnóstico,
disposição, motivo e eventuais inferências. Identificadores devem distinguir
ocorrências repetidas no mesmo snapshot: `(Fistel, Estação)` ou `_id`
isoladamente não garantem essa distinção após a separação de designações.

No novo fluxo, cada ocorrência original deve ter uma disposição principal
reconciliável — mantida, em quarentena ou descartada — e as linhas
inferidas devem ser contabilizadas separadamente. No fluxo legado, a
auditoria deve refletir seu comportamento efetivo, inclusive os descartes
já existentes. Informar o ponto inicial da contagem: filtros aplicados na
consulta Mongo estão fora do universo de linhas já extraídas.

Persistir a auditoria de forma vinculada à execução e à versão das regras,
com detalhes acessíveis apenas conforme a política de dados existente e
resumos agregados para divulgação. Falhas de leitura das regras ou de
persistência da auditoria devem ser explícitas, sem informar sucesso nem
substituir dados anteriores silenciosamente.

## 5. Histórias e critérios de aceitação

As prioridades são ordem sugerida, não datas. Dependências indicam
pré-requisitos reais; investigações independentes podem ocorrer em paralelo.

### SMP-01 — Estabelecer linha de base e contrato

**Prioridade:** P0. **Dependências:** nenhuma.

Como mantenedor, quero comparar os dois modos com um snapshot identificado
antes de alterar o processamento.

- Registrar revisão do código, versão/hash da CSV, data e origem do snapshot,
  configuração, contagens por origem, classificação, status e modo.
- Registrar esquemas, tipos, nomes dos arquivos e comportamento dos logs e
  descartes de `smp`, `smp_full` e das saídas consolidadas.
- Preservar os dados de entrada e permitir repetição com o mesmo snapshot.
  Os números do relatório servem para comparação somente se o mesmo cache
  ainda estiver disponível.
- Documentar falhas de teste preexistentes e limitações de acesso, sem
  classificá-las automaticamente como regressões novas.

### SMP-02 — Aprovar a matriz regulatória

**Prioridade:** P0. **Dependências:** nenhuma.

Como responsável técnico, quero uma matriz de regras revisada para que a
atualização seja justificável e rastreável.

- Comparar as faixas existentes e as quatro faixas ausentes de RF-01 com
  as fontes compiladas de RF-01; anotar também Banda S e a lacuna de 900 MHz.
- Registrar, para cada decisão, os blocos efetivamente aplicáveis, serviço,
  duplexação, vigência, restrições, fonte, data da consulta e responsável.
- Usar as restrições para diagnóstico, não para excluir ocorrências do
  banco por canalização ou validar licenças. Linhas sintéticas
  `CANALIZACAO-SMP` são possibilidades de canalização que orientam a
  consulta do ato, não registros de licença.
- Identificar dúvidas e obter aprovação técnica/regulatória antes de publicar
  qualquer novo arranjo; não marcar frequência ou estação como autorizada
  apenas por constar da [matriz regulatória](research/matriz-regulatoria-smp.md).

### SMP-03 — Representar arranjos e versões

**Prioridade:** P0. **Dependências:** SMP-01, SMP-02.

Como implementador, quero representar os diferentes arranjos sem transformar
suplementos ou TDD em pares FDD artificiais.

- A representação distingue FDD pareado, TDD e suplemento, com unidades,
  limites, vigência, serviço e fonte rastreáveis.
- FDD pareado registra os dois enlaces e sua relação; TDD não exige um
  segundo canal em frequência distinta; suplemento não exige par inventado.
- Regras incompletas, contraditórias ou com limites inválidos produzem erro
  explícito ou diagnóstico de configuração, sem inferência.
- O carregamento legado continua utilizável enquanto a migração não for
  aprovada; versão e atualização das regras são auditáveis.

### SMP-04 — Diagnosticar cobertura e ambiguidades

**Prioridade:** P0. **Dependências:** SMP-03.

Como analista, quero saber por que uma ocorrência corresponde ou não aos
blocos, inclusive quando cobre mais de um bloco adjacente.

- Um intervalo inteiramente coberto por blocos contíguos compatíveis é
  distinguido de um intervalo parcialmente coberto, sem cobertura ou com
  offsets/arranjos incompatíveis.
- Frequência e largura inválidas ou ausentes têm diagnóstico próprio;
  limites exatos seguem uma convenção documentada e aprovada.
- Os exemplos de 892,75 MHz/5 MHz e 2.625 MHz/20 MHz são diagnosticados
  respectivamente como cobertura parcial e conflito de arranjos/offsets,
  sem decisão automática sobre a licença.
- Em modo de diagnóstico, os resultados atuais permanecem inalterados; a
  aplicação de uma nova política à saída requer opção explícita.

**Convenção de diagnóstico aprovada em 10/12/2026:** calcular o intervalo pelo
centro em MHz e pela largura de emissão em kHz, sem arredondar aos limites
dos blocos. Um toque na borda não conta como sobreposição, mas uma emissão
com extremos iguais aos do bloco pode ter cobertura integral. Unir trechos
contíguos apenas quando arranjo, sentido e offset coincidirem; se houver
correspondências incompatíveis, registrar conflito, mesmo se também houver
lacuna. Frequência e largura precisam ser positivas e finitas.

Para diagnosticar sem alterar as saídas, carregar o catálogo com
`load_channel_catalog()` e chamar `diagnose_channel(catalog, frequência_mhz,
largura_khz)` em `extracao.smp_channel_rules`. O resultado inclui a cobertura,
as regras e os sentidos encontrados ou os problemas nos campos de entrada.
A ambiguidade entre TDD e suplemento em 1,5 GHz não é resolvida pela
frequência sozinha. Nenhum diagnóstico determina a validade de uma licença.

### SMP-05 — Gerar apenas inferências rastreáveis

**Prioridade:** P0. **Dependências:** SMP-03, SMP-04.

Como consumidor, quero distinguir uma frequência calculada de uma informação
de licença ou de localização real.

- Para um FDD com cobertura e par coerentes, produzir o par conforme a regra
  aprovada, registrando origem, offset, versão e motivo da inferência.
- Para TDD, suplemento sem par, cobertura parcial, conflito ou dados
  insuficientes, não criar uma nova linha FDD sintética por suposição.
- Preservar a distinção atual entre `MOSAICO-LICENCIAMENTO` e
  `CANALIZACAO-SMP`; qualquer alteração de classe, esquema ou semântica é
  versionada e aprovada antes da publicação.
- A faixa de 26 GHz, após aprovação da matriz, é reconhecida como TDD no
  contexto aplicável, mantendo a ocorrência de origem sem gerar par FDD.

O catálogo aprovado é usado por padrão em `Smp` (também no modo `full`). Ele
grava `smp_catalog.parquet` ou `smp_catalog_full.parquet`, preservando os
artefatos legados separados. Para reverter explicitamente, construir
`Smp(use_legacy_channels=True)`. O diagnóstico de canalização não descarta
observações. Somente um downlink FDD de estação base (`FB` na origem) com
cobertura integral e offset coerente gera um uplink; uplinks observados nunca
são invertidos. O `Log` registra o diagnóstico e, se houver inferência, a
frequência observada, a origem, o offset, a regra, a versão e o SHA-256 do
catálogo. A linha sintética continua sendo `ML` de `CANALIZACAO-SMP`, não uma
licença ou localização de terminal. A política aprovada mantém diagnósticos
de status/validade sem novos filtros, descartes ou quarentena.

### SMP-06 — Investigar uplinks em estações base

**Prioridade:** P1. **Dependências:** SMP-01.

Como analista, quero comparar as evidências disponíveis para entender os
registros classificados como uplink sem presumir erro ou licença inválida.

- Produzir diagnóstico para os registros de interesse com os campos
  disponíveis descritos em RF-04 e indicar campos ausentes ou inacessíveis.
- Verificar se `FreqRxMHz` existe e é confiável na fonte antes de propor
  alteração da projeção; nenhuma frequência é invertida automaticamente.
- Permitir revisar a amostra de 734 linhas do relatório se o snapshot
  estiver disponível, sem exigir que dados futuros reproduzam essa contagem.
- Não divulgar identificadores ou dados técnicos individuais em relatórios
  públicos; registrar conclusões e limitações em formato agregado.

O diagnóstico é somente leitura. Para repetir o recorte histórico, com
acesso autorizado à fonte atual:

```sh
.venv/bin/python -m scripts.smp_uplink_check .rfdatahub-runs/run-kqafkfar \
  --status LIC-LIC-01 --valid-after 2026-11-30 --check-source
```

Sem `--check-source`, apenas os Parquets locais são lidos. A CLI emite
somente agregados; `load_cases()` e `review_cases()` retornam detalhes para
revisão local restrita, sem gravá-los. O cruzamento por chave do documento
preserva ocorrências repetidas e só compara o par quando o Tx e o contexto
da fonte atual coincidem com os do snapshot.

**Resultado de 10/12/2026:** as 734 ocorrências do recorte de 30/11/2026
foram localizadas no cache bruto, com Tx, classe, tipo, tecnologia,
serviço, ato e designação. Todas eram `FB` do tipo `base` (435 WCDMA e
299 LTE). O cache não continha `FreqRxMHz`; na leitura de 10/12, as 734
tinham Rx positivo, diferente de Tx e coincidente com o enlace previsto
pelo catálogo `2026-12-09.1`, sem divergência nos campos comparados.
A leitura atual não comprova o Rx histórico nem explica o sentido
registrado. A referência de consignação não foi confirmada: houve 27
ocorrências com frequência central preenchida, nenhuma com os campos de
limite inicial ou final, e esses campos não provam consignação.
Não há proposta de alterar a projeção, inverter frequências ou validar
licenças a partir desse recorte.

### SMP-07 — Definir política de qualidade e vigência

**Prioridade:** P1. **Dependências:** SMP-01.

Como responsável pelos dados, quero separar o diagnóstico de qualidade da
decisão sobre o que entra na saída principal.

- Registrar status e resultado da comparação da validade de RF com uma
  referência temporal explícita, inclusive valores ausentes, desconhecidos
  e inválidos.
- Documentar e obter aprovação para o tratamento de cada caso, inclusive
  `LIC-EXC-01`, vencidos e data igual à referência; não afirmar que esses
  sinais, isoladamente, resolvem a situação jurídica.
- Sem política aprovada, manter filtros e saídas legados e disponibilizar
  os diagnósticos separadamente.

**Política diagnóstica `2026-12-10.1`, aprovada em 10/12/2026.** Status
e validade são independentes e não alteram filtros, inferências ou saídas.

| Evidência | Tratamento |
|---|---|
| `LIC-LIC-01` / `LIC-EXC-01` | Registrar cada código separadamente, sem concluir que a outorga está vigente ou foi cancelada. |
| Status ausente / desconhecido | Distinguir ausência (nulo ou branco) de código desconhecido; sinalizar para revisão, sem exclusão. |
| Validade antes / igual / depois da referência | Registrar `before`, `equal` ou `after`. A data igual fica em categoria própria: não é vencimento automático nem comprovação de vigência. |
| Validade ausente / ilegível | Registrar `missing` para nulo ou branco e `unreadable` para valores inválidos, formatos ambíguos ou timestamps sem fuso; sinalizar para revisão. |

`extracao.smp_quality.diagnose_quality(Status, Validade_RF, reference=...)`
exige um `datetime` explícito com fuso. Converte a referência e timestamps
de validade com fuso explícito em datas civis de `America/Sao_Paulo`.
Uma data ISO `AAAA-MM-DD` já é uma data civil e não sofre conversão. A
função retorna o status, a relação da validade com a referência e a data
civil usada, sem alterar os valores de origem nem avaliar licenças.

### SMP-08 — Reconciliar e preservar auditoria

**Prioridade:** P1. **Dependências:** SMP-04, SMP-06, SMP-07.

Como operador, quero explicar as diferenças entre entrada, saída, quarentena,
descartes e linhas inferidas.

- Para cada modo e execução, reconciliar ocorrências originais desde o
  ponto de entrada definido em RF-06; manter o vínculo de agrupamentos e
  contar inferências separadamente.
- Registrar motivo, regra e versão; conservar evidências disponíveis tanto
  para registros retidos quanto para registros fora da saída principal.
- Expor contagens agregadas por diagnóstico, disposição, status e versão,
  sem exigir igualdade entre contagens agrupadas e não agrupadas.
- Se a auditoria obrigatória não puder ser persistida, a execução sinaliza
  falha; não publica resultado como se estivesse completo.

**Política aprovada em 10/12/2026:** auditoria opt-in e local. Somente a
conta executora acessa os detalhes. Não sincronizar nem publicar o diretório;
compartilhar apenas `summary.json`. Preservar os arquivos até encerrar a
revisão; a remoção é responsabilidade do operador, conforme a política
institucional. Não há limpeza automática.

Ativar com `Smp(audit_reference=referência_com_fuso, read_cache=True)`. Usar
`full=True` para o modo full e fornecer `channel_catalog` para auditar o
fluxo experimental; sem catálogo, audita-se o legado. Após `update()`,
`save(pasta_local_privada)` retorna o diretório da execução. O modo auditado
não sobrescreve o cache bruto nem as saídas padrão. A pasta da execução só
fica disponível após a gravação de todos os arquivos, incluindo a auditoria.

`occurrences.parquet` identifica as ocorrências após a separação das
designações e associa cada uma ao representante do grupo e à posição na
saída ou no arquivo de descartes, quando aplicável. Membros representados
no resultado contam como ocorrências mantidas, não como novas linhas do
Parquet. `inferences.parquet` vincula cada linha sintética à ocorrência
que a gerou. `summary.json` separa contagens de ocorrências, linhas
observadas, linhas sintéticas e descartes físicos por execução e versão.
Os motivos refletem as etapas efetivas: por exemplo, falta de chaves de
agrupamento, descarte por canalização no legado e filtro de localização.
Não há regra nova de quarentena ou descarte por diagnóstico, status ou
validade; o total de quarentena é zero nesta política.

### SMP-09 — Cobrir cenários e regressões

**Prioridade:** P1. **Dependências:** SMP-03, SMP-04, SMP-05, SMP-06, SMP-07, SMP-08.

Como mantenedor, quero testes que detectem perda de rastreabilidade e
inferências não justificadas.

- Cobrir TDD em 3,5 e 26 GHz, FDD pareado, suplemento sem par e Banda S com
  contexto insuficiente; nenhum caso deve fabricar autorização ou terminal.
- Cobrir 829,5 MHz/5 MHz como uplink, 2.625 MHz/20 MHz como conflito e
  892,75 MHz/5 MHz como cobertura parcial; testar também blocos contíguos,
  limites exatos e largura ausente, zero ou inválida.
- Cobrir status licenciado, excluído, ausente e desconhecido; datas antes,
  iguais, depois e ilegíveis; e preservação da procedência das inferências.
- Exercitar modos agrupado e `full`, duplicatas/designações e reconciliação
  de descartes, quarentena e inferências; falha de persistência é visível.
- Executar os testes pertinentes com as ferramentas do projeto e comparar
  o modo legado com a linha de base, sem introduzir regressões não aprovadas.

Na implementação, usar os testes existentes como ponto de partida:

```bash
.venv/bin/python -m unittest tests.test_full_mode tests.test_full_pipeline_check
```

Quando os caches necessários estiverem disponíveis, o comparador
`scripts/full_pipeline_check.py` pode criar uma linha de base agrupada com
`baseline --sample 50000 --out <diretório>` e compará-la com `compare`
usando a mesma amostra e diretório. Acrescentar testes específicos das novas
regras e comparação própria do modo `full`: o comando `compare` existente
não substitui essa verificação.

### SMP-10 — Validar impacto e liberar progressivamente

**Prioridade:** P1. **Dependências:** SMP-01, SMP-02, SMP-05, SMP-08, SMP-09.

Como responsável pela publicação, quero avaliar o impacto antes de alterar o
resultado consumido pela biblioteca.

- Comparar legado e proposta sobre o mesmo snapshot, em ambos os modos:
  volume por categoria, alterações de frequência/procedência, retenções,
  descartes e impacto nos arquivos consolidados.
- A revisão deve justificar diferenças e tratar as 53 linhas NR como casos
  de teste de impacto, não como licenças individualmente verificadas.
- Medir tempo e memória frente à linha de base; limiares e eventuais
  regressões exigem aprovação antes de ativação.
- Tornar o catálogo aprovado o padrão após a aprovação humana registrada;
  manter `use_legacy_channels=True` como reversão explícita, preservar
  artefatos legados separados e documentar os contratos e diferenças.
- Publicar o novo comportamento somente após aprovação técnica/regulatória,
  decisão de produto sobre políticas pendentes e aceite dos consumidores.

## 6. Métricas e critérios de sucesso

1. **Rastreabilidade:** 100% das ocorrências no universo definido de cada
   execução reconciliadas com sua disposição; inferências contadas à parte.
2. **Segurança da inferência:** zero pares FDD produzidos no novo fluxo para
   TDD, suplemento sem par, cobertura parcial ou conflito de offsets.
3. **Transparência:** todo diagnóstico de canalização e toda inferência
   identificam a versão da regra; contagens por categoria são reproduzíveis
   para o mesmo snapshot e configuração.
4. **Compatibilidade:** com a nova política desativada, o esquema e o
   conteúdo das saídas legadas permanecem equivalentes à linha de base, sem
   mudanças não aprovadas.
5. **Conformidade do processo:** nenhuma regra nova é publicada antes da
   revisão das fontes oficiais e da aprovação responsável. Não se usa
   redução de descartes como substituto dessa revisão.

## 7. Decisões de produto e rollout

Em 15/12/2026, o usuário aprovou manter status e validade como diagnósticos,
sem filtros ou novos descartes/quarentena; aceitou o impacto observado e
registrou o aceite de consumidor por Ronaldo S.A. Batista. A análise
técnica/regulatória aprovou a mudança do padrão após os gates. Os limites
aprovados são regressão máxima de 50% no tempo e 10 GiB na memória. O
benchmark da amostra ficou abaixo desses limites; ver detalhes e limitações
em [`ralph/progress.txt`](../ralph/progress.txt).

O catálogo é o padrão. Para rollback explícito, usar
`Smp(use_legacy_channels=True)`. Esse caminho continua sendo usado pelas
ferramentas de baseline para comparar o comportamento legado. Os arquivos
catalogados (`smp_catalog*.parquet`) são separados dos arquivos legados
(`smp*.parquet`); consumidores devem selecionar o contrato pretendido. A
auditoria detalhada permanece opt-in via `audit_reference` e local.

As 53 ocorrências NR entre 24,4 e 26,6 GHz presentes no cache foram
classificadas agregadamente como TDD com cobertura completa e sem inferências
FDD. Essa análise não verifica autorizações individuais. A publicação de
dados em qualquer serviço externo ou alteração da base de origem não foi
autorizada por esta decisão.
