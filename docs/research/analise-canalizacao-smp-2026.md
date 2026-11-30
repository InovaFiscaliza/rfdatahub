# Análise da canalização do SMP e dos registros descartados

**Data de referência:** 30 de novembro de 2026.

**Escopo:** tabela `canalizacao_smp.csv`, processamento de estações do SMP e
comparação com a regulamentação brasileira de radiofrequências. Esta é uma
análise técnica, não uma decisão sobre a validade de licenças individuais.

## Resumo executivo

**A tabela não é um retrato completo das condições de uso atuais.** Ela ainda
contém diversos pares FDD coerentes com os arranjos nacionais, mas não
representa, entre outros, os arranjos de 1.427–1.518 MHz, 1.890–1.910 MHz,
4.830–4.950 MHz e 24,25–27,90 GHz. Esses arranjos têm regras distintas e
condições de uso: sua existência no regulamento não autoriza,
automaticamente, qualquer estação ou frequência.

A ausência da faixa de 26 GHz tem consequência observável: em um snapshot
local, **53 linhas NR com status `LIC-LIC-01`**, referentes a 15 chaves
distintas de estação, foram classificadas como `Inválida`. Essa faixa já era
objeto do [leilão 5G de 2021 da Anatel](https://www.gov.br/anatel/pt-br/assuntos/5G/leilao-de-espectro-5g),
antes da última alteração da CSV registrada no histórico local. Portanto,
nem toda lacuna decorre de uma alteração normativa recente.

O problema não está limitado à CSV. O algoritmo descarta frequências
classificadas como `Uplink`, aceita uma simples interseção com o bloco de
downlink e descarta intervalos que encontram offsets diferentes. No snapshot
analisado, foram descartadas **790 linhas com `LIC-LIC-01` e validade de RF
posterior à data de referência**, em 136 chaves `(Fistel, Estação)`. Isso
justifica auditoria, mas não prova que cada licença ou dado técnico esteja
correto ou vigente.

O CSV e o código não foram modificados nesta investigação.

## 1. Escopo, dados e limitações

O arquivo estudado é
[`extracao/datasources/arquivos/canalizacao_smp.csv`](../../extracao/datasources/arquivos/canalizacao_smp.csv).
Ele contém 217 linhas; todas apresentam diferenças entre os limites de
downlink e uplink coerentes com o `Offset` declarado. A última alteração
registrada no histórico Git local é de 1º de novembro de 2023, commit
`ad5ad3d`. O SHA-256 do arquivo analisado é
`ca99a91c445c69fee3440ea1f5968d22300f6442a426c6bc0c1646168e7b2da1`;
o `HEAD` da análise era `7aa47164ff35`.

Os notebooks históricos
[`_smp_eda.ipynb`](../../nbs/_smp_eda.ipynb) e
[`_smp_uplink_teórico.ipynb`](../../nbs/_smp_uplink_teórico.ipynb)
apontam a Resolução nº 757/2022 como referência para a tabela. A análise do
comportamento atual usa os módulos Python, especialmente
[`smp.py`](../../extracao/datasources/smp.py) e
[`constants.py`](../../extracao/constants.py).

As contagens foram obtidas dos arquivos locais
`.rfdatahub-runs/run-kqafkfar/smp_full.parquet` e
`smp_full_discarded.parquet`, em modo `full`, cujo `Release.json` registra
30/11/2026 às 12:05:37. São **linhas processadas**, inclusive possíveis
repetições e designações de emissão, e não contagens de locais físicos.
As chaves distintas `(Fistel, Estação)` foram contadas sem divulgar os
identificadores. Esses arquivos de cache podem não estar versionados ou
permanecer disponíveis.

Parte das páginas legislativas não pôde ser recuperada integralmente neste
ambiente por bloqueio de resolução de endereço ou falha de transporte.
Utilizaram-se trechos oficiais indexados da Anatel e outras páginas oficiais
disponíveis; isso **não equivale a uma leitura integral certificada do texto
consolidado**. Antes de alterar a tabela, conferir o texto consolidado, o
PDFF, as regras de transição e os atos individuais. O portal da Anatel
informa que a opção
[“Ativar Texto Compilado”](https://informacoes.anatel.gov.br/legislacao/?view=default)
oculta os trechos revogados.

## 2. Serviço, tecnologia e quadro normativo

Há uma distinção importante na pergunta: **SMP** significa Serviço Móvel
Pessoal; **SCM** significa Serviço de Comunicação Multimídia. No
[Regulamento Geral dos Serviços de Telecomunicações, Resolução nº 777/2025](https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2022-resolucao-777),
o art. 14 define o SMP e o art. 17 define o SCM a partir de estações fixas.
2G, 3G, 4G e 5G são tecnologias, não esses serviços jurídicos; SCM também
pode empregar radiofrequências. O processamento pesquisado filtra
`NumServico = "010"` e, portanto, não é uma análise geral das estações SCM.

As fontes normativas têm papéis diferentes:

1. A [Resolução nº 757/2022](https://informacoes.anatel.gov.br/legislacao/resolucoes/2022/1760-resolucao-757),
   base histórica indicada no repositório, está identificada pela Anatel como
   **revogada**.
2. A [Resolução nº 773/2025](https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2002-resolucao-773)
   aprovou o Regulamento de Condições de Uso de Radiofrequências. Seu anexo
   descreve blocos, duplexação e condições de uso, inclusive para serviços
   de interesse coletivo terrestres devidamente destinados.
3. O [PDFF aprovado pela Resolução nº 789/2026](https://informacoes.anatel.gov.br/legislacao/resolucoes/2026/2157-resolucao-anatel-789)
   substituiu o PDFF da Resolução nº 772/2025. O PDFF trata de atribuição,
   destinação e distribuição; não substitui, por si só, a autorização e as
   condições concretas de uso. A Anatel também anunciou o
   [ePDFF](https://www.gov.br/anatel/pt-br/assuntos/noticias/sistema-epdff-e-lancado-para-facilitar-consulta-do-plano-de-atribuicao-e-destinacao-de-radiofrequencias)
   para consultas.
4. A [Resolução nº 793/2026](https://informacoes.anatel.gov.br/legislacao/resolucoes/2026/2190-resolucao-anatel-793)
   aprovou o novo Regulamento de Uso do Espectro de Radiofrequências, com
   regras gerais e disposições de transição. Não elimina a necessidade de
   consultar a canalização específica e o ato de autorização.

Uma sutileza de cronologia: o art. 3º do ato principal da Resolução
773/2025 revogou a 757/2022 e, mais tarde, esse próprio art. 3º foi
revogado pela Resolução 792/2026, conforme a anotação oficial da 773.
Isso não demonstra restauração automática da 757: a
[LINDB, art. 2º, § 3º](https://www.planalto.gov.br/ccivil_03/decreto-lei/del4657compilado.htm),
afasta a restauração automática salvo disposição em contrário, e a página
oficial da 757 continua a identificá-la como revogada. O art. 3º do ato
principal não deve ser confundido com o art. 3º do regulamento anexo.

## 3. Comparação dos arranjos presentes na CSV

Na tabela abaixo, `+N` significa que o downlink está `N` MHz acima do
uplink. A comparação identifica **correspondência de limites e duplexação**,
não uma autorização para uso em qualquer município, tecnologia ou estação.
Os detalhes de blocos, exceções e transições devem ser verificados na
[Resolução 773/2025](https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2002-resolucao-773)
e no PDFF.

| Faixa de uplink na CSV (MHz) | Downlink na CSV (MHz) | Offset | Comparação |
|---|---:|---:|---|
| 451–458 | 461–468 | +10 | FDD; a 773 prevê blocos de 100 kHz no art. 9º. |
| 703–748 | 758–803 | +55 | FDD, tabela III. |
| 819–849 | 864–894 | +45 | FDD, tabela IV. |
| 898,5–901 | 943,5–946 | +45 | FDD, tabela V. |
| 905–915 | 950–960 | +45 | FDD, tabela V; não unir automaticamente ao trecho anterior. |
| 1.710–1.785 | 1.805–1.880 | +95 | FDD para o arranjo terrestre previsto na 773. |
| 1.920–1.980 | 2.110–2.170 | +190 | FDD, art. 18 e tabela IX. |
| 2.500–2.570 | 2.620–2.690 | +120 | FDD, sujeito às condições da faixa de 2,5 GHz. |

O intervalo 901–905/946–950 MHz **não é um buraco a preencher
automaticamente**: a tabela V da 773 mantém separadas as subfaixas de
898,5–901/943,5–946 e 905–915/950–960 MHz. A faixa de 2,5 GHz também
possui regras de convivência e compartilhamento, inclusive para MMDS;
limites numéricos, isoladamente, não expressam todas essas obrigações.

A CSV representa como `Offset = 0` os trechos **2.300–2.400**,
**2.570–2.620** e **3.300–3.800 MHz**, coerentemente com os arranjos TDD
previstos para esses trechos na 773, sujeitos às respectivas condições.
Em TDD, subida e descida compartilham a frequência em momentos diferentes;
offset zero não significa que uma segunda estação real tenha sido
identificada.

### Cuidado com 1.980–2.010/2.170–2.200 MHz

A CSV acrescenta seis blocos FDD com offset +190 nessa faixa superior. A
tabela IX da 773, para o arranjo terrestre coletivo ali descrito, vai até
1.980/2.170 MHz. A
[Anatel identifica 1.980–2.010 MHz como subida e 2.170–2.200 MHz como descida na Banda S de satélite](https://www.gov.br/anatel/pt-br/assuntos/noticias/anatel-abre-consulta-publica-sobre-direitos-de-exploracao-de-satelite-nas-faixas-de-frequencias-da-banda-s).
Isso **não torna todo uso desses pares ilegal**; indica que o mesmo offset
não basta para inferir uma estação móvel terrestre a partir de uma ERB.
É necessário verificar serviço, aplicação, plano e autorização.

## 4. Arranjos relevantes ausentes da CSV

| Arranjo previsto na 773 | O que falta e cautela |
|---|---|
| **1.427–1.518 MHz** | Arts. 13 e 14, tabela VI: TDD ou, alternativamente, suplemento de enlace em sistemas FDD. Não se deve representar indiscriminadamente toda a faixa por offset zero: um enlace suplementar não fornece, por si só, um par FDD. |
| **1.890–1.910 MHz** | Art. 16, tabela VIII-A: TDD para serviços terrestres de interesse coletivo devidamente destinados, restrito à área de prestação e às condições aplicáveis. |
| **4.830–4.950 MHz** | Art. 24, tabela XIII: TDD. Até 7/9/2028 há restrição a novos licenciamentos ou consignações para serviços coletivos terrestres, com exceção condicionada à ausência de interferência prejudicial aos sistemas ponto a ponto indicados na regra de transição. |
| **24,25–27,90 GHz** | Art. 25, tabela XIV: TDD, sujeito aos blocos, destinação e autorizações. O § 2º limita as transmissões de 25,5–27 GHz a estações de acesso; outras condições de coexistência também se aplicam. |

Esses dispositivos estão na
[Resolução nº 773/2025](https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2002-resolucao-773).
O [planejamento de licitações alterado pela Resolução nº 786/2026](https://informacoes.anatel.gov.br/legislacao/resolucoes/2026/2131-resolucao-786)
inclui, entre outras, faixas de 1,5, 1,9, 4,9 e 26 GHz para o SMP.
Planejamento de licitação **não é licença individual** nem demonstra que
toda a faixa já esteja disponível em qualquer localidade.

No snapshot estudado não havia linhas descartadas com centros nas faixas
1.427–1.518, 1.890–1.910 ou 4.830–4.950 MHz. Havia 53 na faixa
24,25–27,90 GHz. A ausência de linhas no snapshot não prova ausência de
licenças em outras bases ou datas.

## 5. Como o processamento decide o que descartar

O fluxo em [`smp.py`](../../extracao/datasources/smp.py) é:

1. Para cada frequência central `f` e largura de emissão `L` em kHz,
   calcula o intervalo `f ± L/2000` em MHz.
2. Procura **qualquer interseção** com blocos de downlink da CSV. Somente
   se não encontrar interseção de downlink, procura blocos de uplink.
3. Se não encontrar bloco, ou se os blocos encontrados tiverem offsets
   diferentes, classifica a linha como `Inválida`. Se encontrar apenas
   uplink, classifica como `Uplink`.
4. Mantém apenas as linhas classificadas como `Downlink`; as demais são
   adicionadas aos descartes da execução. `Inválida` é um rótulo
   operacional, **não uma conclusão jurídica**.
5. Para offset e largura diferentes de zero, gera uma frequência inferida
   `f - Offset`. Offset zero mantém a linha original, mas não cria uma
   segunda linha.
6. Na saída, a linha original recebe fonte `MOSAICO-LICENCIAMENTO` e classe
   `FB`; a inferida recebe fonte `CANALIZACAO-SMP` e classe `ML`. A linha
   sintética é uma estimativa de frequência: não comprova licença individual
   de terminal nem sua localização real.

O mapeamento em [`constants.py`](../../extracao/constants.py) usa
`FreqTxMHz` como `Frequência` e não inclui a frequência de recepção na
projeção. O notebook histórico registra problemas de qualidade observados
no campo de recepção. Portanto, é apropriado investigá-lo na fonte original,
mas não substituí-lo cegamente pela inferência.

### Dois efeitos de borda diferentes

**Offsets mistos.** Uma linha LTE de 2.625 MHz com largura de 20 MHz ocupa,
na aproximação do código, 2.615–2.635 MHz: há interseção com o TDD
2.570–2.620 (`Offset = 0`) e com o downlink FDD 2.620–2.690
(`Offset = 120`). O código a descarta como `Inválida`. Há três linhas
`LIC-LIC-01` assim no snapshot, em uma chave de estação. O descarte não
decide se o dado ou a autorização individual está correto.

**Interseção parcial aceita.** Uma linha observada de 892,75 MHz e largura
de 5 MHz cobre, na mesma aproximação, 890,25–895,25 MHz, embora o limite
superior de downlink na CSV seja 894 MHz. O algoritmo aceita a interseção e
infere 847,75 MHz; com a mesma largura, o intervalo inferido é
845,25–850,25 MHz, além do limite 849 MHz da CSV. Foram encontradas
**10.906 linhas originais FDD mantidas** cuja largura extrapola parcialmente
a cobertura de downlink da própria CSV; 8.988 tinham `LIC-LIC-01`.
Para essa contagem, blocos adjacentes com o mesmo offset foram considerados
em conjunto. Isto mostra uma limitação da regra de processamento, **não
prova irregularidade**: a largura de emissão não é necessariamente o bloco
autorizado, e a própria tabela pode estar incompleta.

## 6. Resultado quantitativo do snapshot

| Resultado da classificação | `LIC-LIC-01` | `LIC-EXC-01` | Total |
|---|---:|---:|---:|
| Descartada como `Uplink` | 734 | 45 | 779 |
| Descartada como `Inválida` | 56 | 48 | 104 |
| **Total descartado** | **790** | **93** | **883** |

As 790 linhas `LIC-LIC-01` tinham `Validade_RF` posterior a 30/11/2026 e
correspondem a 136 chaves distintas `(Fistel, Estação)`. Nas linhas
descartadas, antes de `input_fixed_columns`, todas apresentavam classe
`FB` e tipo `base` vindos dos dados de origem. Não é correto presumir que
essas 734 linhas classificadas como uplink sejam simplesmente registros de
terminais móveis.

Entre as 734 classificadas `Uplink`, há 435 linhas WCDMA e 299 LTE, em
120 chaves distintas. Os centros mais frequentes incluem 829,5 MHz
(489 linhas), 1.730 MHz (180), 2.545 MHz (41) e 2.560 MHz (24). A
classificação resulta da comparação com a tabela; a causa do aparente
desencontro entre `FreqTxMHz`, classe da estação e sentido do enlace deve
ser investigada na origem e nos atos aplicáveis.

Para reproduzir as contagens das linhas `LIC-LIC-01` descartadas com
validade posterior à data de referência, se o cache ainda estiver disponível:

```python
import pandas as pd

df = pd.read_parquet(".rfdatahub-runs/run-kqafkfar/smp_full_discarded.parquet")
validade = pd.to_datetime(df["Validade_RF"].astype("string"), errors="coerce")
licenciadas = df[df["Status"].eq("LIC-LIC-01") & validade.gt("2026-11-30")]
print(licenciadas["Canalização"].value_counts())
print(licenciadas[["Fistel", "Estação"]].drop_duplicates().shape[0])
```

O resultado é 734 linhas `Uplink`, 56 `Inválida` e 136 chaves distintas.

Das 56 classificadas `Inválida`, **53 são NR com centros entre 24,4 e
26,6 GHz** (15 chaves distintas; 51 designações com largura de 100 MHz e
duas com 200 MHz), fora da CSV. As outras três são as linhas LTE de
2.625 MHz/20 MHz que encontram offsets diferentes. Mesmo quando um código
de status e a data sugerem vigência, não foi feita conferência de cada
autorização, estação ou frequência.

A saída principal contém 2.376.805 linhas originais e 2.158.480 linhas
sintéticas. Das originais, 218.325 tinham offset zero: 178.376 em
3,3–3,8 GHz, 39.311 em 2,3 GHz e 638 no trecho TDD de 2,5 GHz. Elas foram
mantidas sem gerar uma segunda linha, comportamento esperado do algoritmo
para TDD.

### Status e validade não são verificados integralmente

O filtro Mongo em `constants.py` exige `DataValidade` não vazia, mas não
exige data futura; o filtro por `Status.state` está comentado. Entre as
linhas originais mantidas havia 2.316.533 com `LIC-LIC-01`, 60.256 com
`LIC-EXC-01` e 16 com status nulo. Das `LIC-LIC-01` mantidas, 25.336
apresentavam `Validade_RF` anterior a 30/11/2026. Também foram geradas
60.250 linhas sintéticas a partir de registros com `LIC-EXC-01`.

Em documentação oficial do Mosaico, `LIC-LIC-01` aparece como
[“Licenciada”](https://sistemas.anatel.gov.br/anexar-api/publico/anexos/download/08dfd7be0c4354622b7fcbc979d7099e)
e `LIC-EXC-01` identifica
[emissões excluídas](https://sistemas.anatel.gov.br/anexar-api/publico/anexos/download/fd39eb0a629e37f640cbd7ae65172953).
O status e a data são sinais úteis de qualidade, mas não substituem a
verificação dos atos, eventuais prorrogações e situação individual.

## 7. Recomendações

1. **Atualizar a referência normativa, não apenas acrescentar frequências.**
   Reconciliar a CSV com o texto consolidado da 773, o PDFF e os atos
   aplicáveis, registrando fonte, vigência, serviço, duplexação, blocos e
   restrições. Priorizar a faixa de 26 GHz, que já aparece no snapshot.
2. **Modelar arranjos distintos.** Separar FDD pareado, TDD e enlaces
   suplementares; não presumir um offset FDD para a Banda L nem gerar um
   terminal sintético para TDD. Tratar a Banda S conforme o serviço e a
   aplicação efetivamente autorizados.
3. **Revisar a classificação por interseção.** Identificar cobertura parcial
   e offsets mistos como casos para auditoria, verificando o bloco autorizado
   e os efeitos nos consumidores antes de mudar a regra ou dividir linhas.
   Preservar os dados de origem e o motivo da decisão.
4. **Investigar os uplinks classificados em estações base.** Comparar
   `FreqTxMHz`, eventual frequência de recepção disponível na fonte,
   classe, tecnologia, serviço, ato e consignação. Não presumir inversão de
   campos nem apagar essas linhas como se fossem necessariamente ilegais.
5. **Tratar qualidade e vigência separadamente da canalização.** Definir uma
   política explícita para status, vencimento, linhas excluídas e registros
   ambíguos; manter quarentena ou trilha de auditoria e verificar o impacto
   sobre as saídas existentes.
6. **Adicionar testes de regressão** para TDD, faixa de 26 GHz,
   suplementação FDD, intervalos nos limites, cobertura parcial e offsets
   mistos, além de registrar a origem sintética das linhas inferidas.

O próximo passo seguro é a validação técnica e regulatória dos atos e do
texto consolidado antes de publicar uma nova tabela ou mudar a semântica da
saída.
