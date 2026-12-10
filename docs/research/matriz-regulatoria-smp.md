# Matriz regulatória do SMP (SMP-02)

**Data da consulta:** 30 de novembro de 2026.
**Status:** **APROVADA COMO MATRIZ GERAL DE CANALIZAÇÃO** (09/12/2026; seção 10).
**Responsável pela revisão técnica/regulatória:** Ronaldo S.A. Batista.
**Atualização de verificação nos PDFs locais:** 9 de dezembro de 2026 (data de
revisão informada pelo usuário). As fontes locais F1-PDF e F2-PDF (seção 2) foram
exportadas em 02/12/2026; este texto **não** afirma que elas refletem o estado
normativo de 09/12/2026. As observações `Revisão:` das seções 7 e 8 são **notas
humanas sem nome, data ou decisão formal registrados**; foram preservadas como
escritas e **não contam como a aprovação exigida** (seção 10).

**Convenção de rótulos nas verificações desta atualização:** **[Fonte]** = texto
do PDF local, com página física do PDF; **[Análise]** = leitura do revisor
desta atualização, passível de contestação; **[Não verificado]** = não confirmado
nas duas fontes locais.

> **Aviso obrigatório.** Este documento reúne evidências de fontes oficiais para
> subsidiar a revisão humana. Ele **não substitui** a revisão técnica e regulatória
> explícita exigida pela story SMP-02, **não é parecer sobre licenças** e **não
> autoriza** estação, frequência ou arranjo individual. Uma faixa prevista em
> regulamento não prova autorização, vigência de outorga ou direito de uso de
> uma estação específica.
> O aceite da matriz não autoriza publicar ou ativar regras no pipeline.

## 1. Normalização de unidades

O PRD (`ralph/prd.json`, D5) escreve `1.427–1.518`, `1.890–1.910` e `4.830–4.950`
com sufixo "MHz". O ponto é separador de milhar da grafia brasileira. Os
textos oficiais usam essa mesma grafia: "1.427 MHz a 1.518 MHz" é 1.427 a
1.518 MHz, o que equivale a 1,427–1,518 GHz.

Neste relatório as faixas aparecem como os atos as escrevem, com a unidade
oficial e o equivalente entre parênteses quando útil:

| Faixa (grafia oficial) | Equivalente |
|---|---|
| 1.427–1.518 MHz | 1,427–1,518 GHz |
| 1.890–1.910 MHz | 1,890–1,910 GHz |
| 4.830–4.950 MHz | 4,830–4,950 GHz |
| 1.980–2.010 MHz / 2.170–2.200 MHz (Banda S) | em MHz |
| 24,25–27,90 GHz | em GHz |

O sufixo "MHz" do PRD, lido literalmente com o ponto como decimal, estaria
errado. Esse sufixo não deve ser copiado para dados ou código sem esta
normalização.

## 2. Fontes consultadas e limites de acesso

| ID | Fonte | URL | Estado do acesso |
|---|---|---|---|
| F1 | Resolução Anatel nº 773, de 16/01/2025 (Regulamento de Condições de Uso de Radiofrequências). DOU 22/01/2025. Vigência: 03/02/2025 (art. 4º da Resolução). Processo 53500.045607/2022-68. "Atualização mais recente" na página: 12/11/2026. | https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2002-resolucao-773 | **Lida integralmente** por download da página HTML (leitura de 30/11/2026; não reaberta em 09/12/2026). Ver ressalva 2.1. |
| F2 | Resolução Anatel nº 789, de 2026 (aprova o PDFF). Deliberação na Reunião nº 955, de 02/07/2026. DOU 13/07/2026. Processo 53500.003291/2025-80. "Atualização mais recente" na página: 01/10/2026. | https://informacoes.anatel.gov.br/legislacao/resolucoes/2026/2157-resolucao-anatel-789 | **Lida por extração de texto** (leitura de 30/11/2026, sem layout) e, na verificação de 09/12/2026, com `pdftotext -layout` a partir de F2-PDF. A extração **sem** layout perde a estrutura de colunas; a **com** layout a recupera. Ver ressalva 2.2. |
| F3 | Notícia da Anatel sobre a Consulta Pública nº 18/2023 (Banda S) | https://www.gov.br/anatel/pt-br/assuntos/noticias/anatel-abre-consulta-publica-sobre-direitos-de-exploracao-de-satelite-nas-faixas-de-frequencias-da-banda-s | **Acesso direto bloqueado** por verificação anti-robô (captcha). Só foi vista pelo trecho devolvido por busca web. |
| F4 | Resolução nº 777/2025 (RGST), nº 793/2026 (novo Regulamento de Uso do Espectro) e nº 792/2026 | `docs/research/analise-canalizacao-smp-2026.md` e seções "Revogado" de F1 | **Não lidas diretamente aqui.** A 792/2026 é citada apenas pela anotação na página da 773. |
| F1-PDF | PDF local da 773: [`Resolução_773_Regulamento_de_Uso_do_Espectro.pdf`](Resolução_773_Regulamento_de_Uso_do_Espectro.pdf), 21 p. Título "SEI/ANATEL - 13155201 - Resolução"; cabeçalho de impressão "02/12/2026, 11:06"; "Boletim de Serviço Eletrônico em 22/01/2025", "DOU de 22/01/2025, seção 1, página 88"; assinatura de 21/01/2025 (p. 1–2). | arquivo local, sem acesso web | **Lido integralmente** com `pdftotext -layout` (p. 1–21). **É impressão da publicação original assinada (SEI 13155201), sem marcas de alteração** (nenhuma ocorrência de "Revogado", "Redação dada" ou "792" no texto extraído). Ver 2.1. |
| F2-PDF | PDF local do PDFF: [`Resolução_789_PDFF.pdf`](Resolução_789_PDFF.pdf), 188 p. Título "Anatel - Resolução Anatel nº 789, de 06 de julho de 2026"; "Publicado: 13 de julho de 2026 06:39 / Atualização mais recente: 01 de outubro de 2026 09:43"; "Este texto não substitui o publicado no DOU de 13/07/2026"; impressão de 02/12/2026. | arquivo local, sem acesso web | **Lido** nas partes aplicáveis: resolução e anexo, arts. 1–19 (p. 1–7); Anexo IV nas linhas de 898,5–960 MHz (p. 66–69), 1.427–1.525 MHz (p. 71–72), 1.710–2.300 MHz (p. 77–80), 4.800–5.000 MHz (p. 88) e 24,25–28,5 GHz (p. 113–116); Anexos VII e VIII (p. 184–188). O restante do Anexo IV e os Anexos V e VI não foram lidos. Ver 2.2. |

As leituras de F1-PDF e F2-PDF cobrem apenas o texto contido nesses arquivos.
Não foram obtidos nem lidos nesta pesquisa, por decisão de escopo registrada
nas revisões da seção 7: os atos individuais de requisitos técnicos e
operacionais citados pelo art. 2º, § 1º da 773; o edital do leilão 5G
(26 GHz, 3,5 GHz, 700 MHz) e os termos de autorização; os atos SOR; a Resolução
792/2026 e demais atos posteriores à 773; o texto de qualquer ato que trate da
Banda S além do que está no PDFF. O PDF do DOU do PDFF e a opção "Ativar Texto
Compilado" da página da 773 também não foram obtidos. Planalto não foi
consultado diretamente (ver seção 9).

### 2.1. Ressalva sobre "versão consolidada" da 773

A página F1 traz texto com anotações de revogação, como o art. 3º da
Resolução ("Revogado pela Resolução Anatel nº 792, de 14 de outubro de 2026").
A página afirma: "Este texto não substitui o publicado no DOU". A única
resolução posterior citada no texto é a 792/2026. A leitura inicial não
encontrou outras marcas de alteração (por exemplo, "Redação dada por"). A
conferência humana da fonte compilada está registrada na seção 10; não houve
verificação independente das alterações por atos posteriores.

**Atualização (revisão de 09/12/2026): proveniência do PDF local da 773.**

- **[Fonte]** O PDF local (F1-PDF, p. 1–2) é a impressão do documento SEI nº
  13155201 na forma publicada em 22/01/2025: cabeçalho "Boletim de Serviço
  Eletrônico em 22/01/2025 / DOU de 22/01/2025, seção 1, página 88", assinatura
  eletrônica de 21/01/2025 e o **art. 3º da Resolução ("Revogar [...] a
  Resolução nº 757") sem nenhuma anotação** (F1-PDF, p. 2). O texto extraído não
  contém "Revogado", "Redação dada" nem a referência à Resolução 792.
- **[Fonte]** A página F1 (HTML), conforme a leitura de 30/11/2026 descrita no
  início desta seção, traz o mesmo art. 3º marcado como "Revogado pela Resolução
  Anatel nº 792, de 14 de outubro de 2026" e "Atualização mais recente:
  12/11/2026". **Há, portanto, diferença de proveniência entre F1 e F1-PDF.**
  Não foi possível reabrir F1 nesta atualização (seção 9).
- **[Fonte, aceite humano]** Em 09/12/2026, o revisor declarou ter conferido a
  versão compilada na fonte oficial e aceitou F1-PDF como sua reprodução
  para o escopo da matriz (seção 10). A diferença de anotação no art. 3º
  do ato principal permanece registrada; ela não é uma diferença demonstrada
  no anexo. A conferência do compilado é evidência do revisor, não uma nova
  verificação automatizada do portal nem uma análise da Resolução 792/2026.

### 2.2. Ressalva sobre o PDFF

O texto extraído da tabela do PDFF **sem layout** (`pdftotext` simples)
desalinha colunas. Em cada linha de faixa, os serviços e as referências a atos,
como "Ato SOR nº 3544/21", aparecem em sequência, e a atribuição de cada ato a
cada serviço parece ambígua. Essa foi a base da versão de 30/11/2026.

**Atualização (revisão de 09/12/2026), após ler F2-PDF com `pdftotext -layout`:**

- **[Fonte]** O Anexo IV do PDFF (p. 11–143) tem **quatro colunas**: "REGIÃO 2",
  "BRASIL" (atribuição), "DESTINAÇÃO" e "INSTRUMENTOS" (F2-PDF, p. 11). A extração
  com layout recupera as colunas e as linhas por faixa. O que o rascunho listava
  como "serviços da linha" misturava, em alguns casos, a coluna **Brasil**
  (serviços de radiocomunicação, como FIXO, MÓVEL e MÓVEL POR SATÉLITE) com a
  coluna **Destinação** (serviços de telecomunicações, como MÓVEL PESSOAL e
  COMUNICAÇÃO MULTIMÍDIA). As células de serviços dos itens D5-d, D5-e e D5-f abaixo
  foram corrigidas para a coluna Destinação.
- **[Fonte]** Na coluna Destinação, o texto em **maiúsculas** indica categoria
  primária, e o texto com só a inicial maiúscula indica categoria secundária
  (PDFF, anexo, art. 9º, I–II, p. 6). Exemplo: em 1.895–1.900 MHz, MÓVEL PESSOAL
  está em maiúsculas e "Telefônico Fixo Comutado" não (F2-PDF, p. 77–78).
- **[Fonte]** A coluna **Instrumentos** informa a regulamentação aplicável, "não
  possuem força normativa" e têm "conteúdo meramente informativo" (PDFF, anexo,
  art. 8º, I–II, p. 6). Os instrumentos aparecem **por linha de faixa**, não por
  serviço: por exemplo, 1.492–1.518 MHz lista quatro serviços e cinco instrumentos
  (a Res. 773/25 e quatro atos SOR) (F2-PDF, p. 72).
- **[Análise]** Portanto, a associação "serviço↔ato SOR" **não é definida pela
  estrutura do PDFF**: ela não é recuperável pela posição vertical das células e
  o PDFF não a estabelece. Isso responde à dúvida 8 da seção 8 no sentido de que
  o PDFF não traz essa associação, e a revisão da seção 7 já retira os atos SOR do
  escopo. A 773 aparecer na coluna Instrumentos de uma linha **não prova** que a 773
  tenha tabela de blocos para a faixa (exemplo: 1.980–2.010 MHz, F2-PDF, p. 78,
  sem bloco na 773).
- **[Fonte]** As referências "PDFF, nota N" (N numérico) usadas na versão anterior
  são, na verdade, **itens do Anexo VIII** ("Condições específicas dos serviços
  destinados em determinadas faixas de frequências", F2-PDF, p. 185–188), previstos
  no PDFF, anexo, arts. 14 e 19 (p. 7). As "Notas específicas do Brasil" são o
  **Anexo VII** e têm código com "B" (por exemplo B10.12; F2-PDF, p. 184–185).
  Onde este documento dizia "nota nacional nº 11", leia-se **Anexo VIII, item 11**.

## 3. Resumo das constatações

1. A 773 (F1) trata de forma distinta quatro dos arranjos pedidos em D5:
   1.427–1.518 MHz (TDD, com alternativa FDD suplementar), 1.890–1.910 MHz
   (TDD), 4.830–4.950 MHz (TDD) e 24,25–27,90 GHz (TDD). Nenhum deles é um par FDD.
2. **A Banda S (1.980–2.010 / 2.170–2.200 MHz) não tem tabela de blocos na 773.**
   Os blocos 1.920–1.980 / 2.110–2.170 MHz (Tabela IX, FDD) cobrem apenas
   parte do pareamento. No PDFF (F2), uso terrestre em 1.980–2.010 e
   2.170–2.200 MHz é limitado à "infraestrutura complementar" de serviços
   satelitais (Anexo VIII, item 11). A 773 também admite que sistemas via
   satélite e terrestres de infraestrutura complementar nessas mesmas faixas
   usem "a canalização mais adequada à aplicação pretendida" (art. 2º, § 4º do
   anexo, F1-PDF, p. 3). Nenhuma das duas fontes locais define par FDD terrestre
   de SMP nessa faixa.
3. A lacuna 901–905 / 946–950 MHz **existe nos instrumentos**. A Tabela V da
   773 não tem bloco nessas subfaixas e o PDFF não destina MÓVEL PESSOAL a elas
   (901–902 e 946–950 MHz não listam Móvel Pessoal na coluna Destinação, 902–905
   também não; F2-PDF, p. 67 e 68–69). Os blocos vizinhos têm limites diferentes entre
   si e não se deve preenchê-la por inferência.
4. As restrições transitórias de 4.830–4.950 MHz (art. 33, XIX e XX da 773) têm
   datas específicas (7/9/2028 e 6/9/2028). Elas estão **só na 773**: o PDFF não
   traz item do Anexo VIII para 4.830–4.950 MHz.
5. Há **inconsistências internas no próprio texto da 773** (seção 8) que exigem
   decisão humana antes de qualquer dado ser codificado. As notas `Revisão:` da
   seção 8 já indicam um tratamento humano para cada uma; a verificação nos PDFs
   locais e o estado de cada ponto estão em cada item da seção 8 e na seção 8.1.
6. **[Fonte]** O PDF local da 773 é a impressão da publicação original (SEI
   13155201), sem marcas de alteração, e a página F1 marcava o art. 3º como
   revogado pela 792/2026. O PDF local **não pode ser tratado como texto
   consolidado atualizado** (seção 2.1).
7. **[Fonte]** Em 1.427–1.518 MHz, 1.890–1.910 MHz, 4.830–4.950 MHz e
   24,25–27,90 GHz, a 773 usa **uma coluna de frequência** por bloco (TDD).
   O art. 14 permite usar os blocos da Tabela VI em FDD só como "suplemento ao
   enlace de descida ou de subida". O art. 25 (26 GHz) **não tem parágrafos** no
   PDF (F1-PDF, p. 14–15); as condições de coexistência aplicáveis estão
   listadas em D5-d.
8. **[Análise]** Preservar uma ocorrência observada no banco como evidência
   primária **não equivale a certificar autorização**, e uma linha sintética
   `CANALIZACAO-SMP` é só candidata de canalização e auxílio de consulta
   (seção 8.1).

## 4. Matriz por decisão

Legenda: "773" = F1 (e F1-PDF); "PDFF" = F2 (e F2-PDF). Artigos e tabelas são os do **anexo** da 773,
salvo menção. SMP = Serviço Móvel Pessoal. "Serviços de interesse coletivo
terrestres devidamente destinados" é a redação da 773.

**Correção de rastreabilidade (atualização de 09/12/2026).** Nas linhas abaixo,
"PDFF, nota(s) N" com N numérico significa **PDFF, Anexo VIII, item(ns) N**
(F2-PDF, p. 185–188), e "nota B10.x" significa **PDFF, Anexo VII** (F2-PDF,
p. 184–185). Nas linhas "Serviço", as listas do PDFF referem-se à coluna **Destinação**
do Anexo IV, exceto onde indicado. As páginas citadas são as páginas físicas dos PDFs
locais. Cada tabela termina com uma linha "Verificação nos PDFs locais" que
distingue **[Fonte]**, **[Análise]** e **[Não verificado]**.

### D5-a. 1.427–1.518 MHz (faixa de 1.500 MHz)

| Item | Evidência |
|---|---|
| Serviço | 773, art. 13: "serviços de interesse coletivo terrestres devidamente destinados". PDFF: a linha da faixa lista Móvel Pessoal, Comunicação Multimídia, Telefônico Fixo Comutado e Limitado Privado (1.427–1.429, 1.429–1.452, 1.452–1.472, 1.472–1.492 e 1.492–1.518 MHz; ver F2, trechos citados em 2.2). |
| Duplexação | **TDD** (773, art. 13). **Alternativa:** 773, art. 14: os blocos da Tabela VI "podem ser utilizados por sistemas que empregam método de duplexação por divisão de frequência (FDD), para **suplemento ao enlace de descida ou de subida**". Isso é suplemento de enlace único, **não** par FDD. |
| Blocos | Tabela VI: 18 blocos de 5 MHz, nº 1 = 1.427–1.432 MHz até nº 18 = 1.512–1.517 MHz, com a mesma frequência para móvel e base ("Transmissão da estação móvel/terminal e da estação base/nodal/repetidora"). **O bloco 18 termina em 1.517 MHz, não em 1.518 MHz** (ver seção 8). |
| Vigência | 773 em vigor desde 03/02/2025 (art. 4º da Resolução). |
| Restrições | Art. 13, parágrafo único: a largura de faixa ocupada não deve causar interferência prejudicial entre blocos adjacentes. Art. 33, XIV: sob as condições das Resoluções nº 198/1999 e nº 391/2005, não podem ser expedidas novas autorizações nem prorrogadas as vigentes; sistemas anteriores seguem pelo prazo remanescente, sem causar interferência nem pedir proteção. Art. 2º da Resolução: o art. 44-A do Regulamento de Uso do Espectro (RUE, Res. 671/2016) exige, para consignar radiofrequências a sistemas TDD, documento de coordenação com outras prestadoras em blocos iguais ou adjacentes (inclusive áreas limítrofes e fronteiras). PDFF, Anexo VIII, itens 4 e 5: a faixa 1.487–1.517 MHz será autorizada **preferencialmente para redes privativas**, e sistemas terrestres de interesse coletivo nela não podem causar interferência nem pedir proteção em relação a estações de sistemas terrestres do Serviço Limitado Privado. PDFF, Anexo VIII, itens 9 e 10: restrições do Serviço Limitado Móvel Aeronáutico em 1.452–1.472 MHz. |
| Fonte oficial | F1 (arts. 13, 14, 33-XIV; Tabela VI; art. 2º da Resolução); F2 (Anexo IV, linhas de 1.427–1.518 MHz; Anexo VIII, itens 4, 5, 9, 10). |
| Individuais / pendências | Os atos SOR citados na linha do PDFF (por exemplo nº 3544/21, 2962/21, 915/24, 16539/23) **não foram lidos** e estão fora do escopo (seção 7). Ato de requisitos técnicos e operacionais (art. 2º, § 1º da 773): não localizado. |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** Art. 13 (TDD) e Tabela VI: 18 blocos de 5 MHz, nº 1 = 1.427 a 1.432 até nº 18 = 1.512 a 1.517, em **coluna única** de frequência para estação móvel/terminal e base/nodal/repetidora (F1-PDF, p. 8). Art. 14: os mesmos blocos "podem ser utilizados" em FDD "para suplemento ao enlace de descida ou de subida" (F1-PDF, p. 8). Art. 33, XIV (F1-PDF, p. 19–20): a vedação de novas autorizações e prorrogações é "sob as condições de uso estabelecidas nas Resoluções nº 198/1999 nº 391/2005, **sem prejuízo do licenciamento ou das consignações associados à prestação do serviço**" (cláusula que a versão anterior desta linha não reproduziu). PDFF, Anexo IV: as linhas 1.427–1.429 (p. 71) e 1.429–1.452, 1.452–1.472, 1.472–1.492 e 1.492–1.518 MHz (p. 72) trazem, em maiúsculas (primário), COMUNICAÇÃO MULTIMÍDIA, LIMITADO PRIVADO, MÓVEL PESSOAL e TELEFÔNICO FIXO COMUTADO. Anexo VIII, itens 4 e 5 (p. 186) citam **1.487 – 1.517 MHz** (não 1.518); item 9 (p. 186): os sistemas autorizados do Serviço Limitado Móvel Aeronáutico (telemetria) em 1.452–1.472 MHz "não podem causar interferência prejudicial nem reivindicar proteção a partir de 1º de janeiro de 2024"; item 10 (p. 186–187): a área de autorização desse serviço "se restringe" a municípios listados em 1.452–1.472 e 2.200–2.290 MHz.<br>**[Fonte, nota humana]** Seção 8, item 1: "Dada a omissão, não considerar como um bloco" (1.517–1.518 MHz).<br>**[Análise]** A Tabela VI e o art. 14 não indicam um par de enlaces: o art. 14 aproveita o **mesmo** bloco para **um** sentido, e o texto não diz qual sentido vale para qual bloco; escolher o sentido seria decisão de modelagem, não leitura do texto. Para regras sintéticas, só os 18 blocos de 1.427–1.517 MHz têm base textual; 1.517–1.518 MHz não gera candidato; o suplemento FDD pode ser, no máximo, um rótulo dos mesmos blocos, **sem par e sem offset**; os itens 4, 5, 9 e 10 do Anexo VIII e o art. 33-XIV são metadados/diagnósticos, não critério de exclusão.<br>**[Não verificado]** Que bloco e sentido um sistema FDD suplementar usa na prática; atos de requisitos técnicos; áreas de prestação; efeito de qualquer ato posterior à publicação original da 773. |

**Distinção D5/story:** TDD é o arranjo principal; FDD suplementar é uma
alternativa que usa os mesmos blocos para **um** sentido. Não representar
como par com offset.

### D5-b. 1.890–1.910 MHz

| Item | Evidência |
|---|---|
| Serviço | 773, art. 16: "serviços de interesse coletivo terrestres devidamente destinados". PDFF: a linha de 1.885–1.895, 1.895–1.900 e 1.900–1.910 MHz lista Comunicação Multimídia, Limitado Privado, Móvel Pessoal e Telefônico Fixo Comutado. |
| Duplexação | **TDD** (art. 16). |
| Blocos | Tabela VIII-A: quatro blocos de 5 MHz: 1.890–1.895, 1.895–1.900, 1.900–1.905 e 1.905–1.910 MHz; frequência única por bloco. |
| Vigência | Em vigor desde 03/02/2025. |
| Restrições | Art. 33, XVI: em 1.880–1.885, **1.895–1.920** e 1.980–1.990 MHz não podem ser expedidas novas autorizações nem prorrogadas, sob a Resolução nº 453/2006; sistemas anteriores podem operar "até 08 de fevereiro de 2024, ou pelo prazo remanescente, o que ocorrer primeiro". **A data já passou na data desta consulta.** A faixa 1.895–1.910 MHz está dentro do intervalo do inciso XVI e dentro da Tabela VIII-A, o que precisa de leitura humana (seção 8). PDFF, Anexo VIII, itens 4 e 5: 1.900–1.910 MHz será autorizada preferencialmente para redes privativas, e sistemas terrestres de interesse coletivo não podem causar interferência nem pedir proteção em relação a estações de sistemas terrestres do Serviço Limitado Privado. Art. 44-A do RUE (coordenação TDD). |
| Faixas vizinhas, não pedidas em D5 | 1.880–1.885 e 1.910–1.920 MHz: art. 17, Tabela VIII-B, **STFC** (acesso fixo sem fio), TDD, "somente em regime de compartilhamento entre as prestadoras do STFC". Não são SMP. |
| Fonte oficial | F1 (arts. 16 e 17, 33-XVI, Tabelas VIII-A e VIII-B); F2 (Anexo IV, linhas 1.880–1.920 MHz; Anexo VIII, itens 4 e 5). |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** Art. 16 e Tabela VIII-A (F1-PDF, p. 9): 4 blocos de 5 MHz, 1.890–1.895 a 1.905–1.910 MHz, TDD, "restrita à respectiva área de prestação", coluna única. Art. 33, XVI (F1-PDF, p. 20): "[...] 1.880 – 1.885 MHz, 1.895 – 1.920 MHz e de 1.980 – 1.990 MHz não podem ser expedidas novas autorizações [...] ou prorrogadas as autorizações em vigor, **sob as condições de uso estabelecidas na Resolução nº 453/2006, sem prejuízo do licenciamento ou das consignações associados à prestação do serviço**"; transição para sistemas já autorizados "até 08 de fevereiro de 2024, ou pelo prazo remanescente da autorização, o que ocorrer primeiro". PDFF, Anexo IV (F2-PDF, p. 77–78): 1.885–1.895 e 1.900–1.910 MHz com COMUNICAÇÃO MULTIMÍDIA, LIMITADO PRIVADO, MÓVEL PESSOAL e TELEFÔNICO FIXO COMUTADO em maiúsculas (primário); em 1.895–1.900 MHz, MÓVEL PESSOAL continua primário e "Telefônico Fixo Comutado" aparece como secundário. As linhas 1.880–1.885 e 1.910–1.920 MHz **não** trazem Móvel Pessoal, o que é coerente com a Tabela VIII-B (STFC).<br>**[Fonte, nota humana]** Seção 8, item 3: "Vale a Tabela VIII-A".<br>**[Análise]** O inciso XVI veda novas autorizações e prorrogações "sob as condições" da Res. 453/2006 (a mesma construção dos incisos XIV, X, XV e IX), e a Tabela VIII-A é o arranjo atual da faixa pelo art. 16. A leitura que faz a Tabela VIII-A prevalecer para o arranjo atual **é coerente com o texto**, mas é **leitura do revisor**: a 773 não diz, no inciso XVI, qual regra prevalece sobre qual, e esta análise **não conclui sobre a legalidade de nenhuma autorização individual**. Para regras sintéticas, vale a Tabela VIII-A (4 blocos). A transição já vencida e o item 33-XVI são metadados/diagnósticos, não critério de exclusão de registros observados.<br>**[Não verificado]** Existência de um ato posterior que trate do inciso XVI; autorizações individuais de 1.895–1.910 MHz. |

### D5-c. 4.830–4.950 MHz (faixa de 4.900 MHz)

| Item | Evidência |
|---|---|
| Serviço | 773, art. 24: "serviços de interesse coletivo terrestres devidamente destinados". PDFF, linha 4.830–4.950 MHz: lista Comunicação Multimídia, Limitado Privado, Móvel Pessoal, Telefônico Fixo Comutado e Aplicação de Radioastronomia (SMP aparece na lista). |
| Duplexação | **TDD** (art. 24). |
| Blocos | Tabela XIII: 24 blocos de 5 MHz, do nº 1 (4.830–4.835) ao nº 24 (4.945–4.950 MHz). **O texto impresso do bloco 10 é "4.875 a 4.480"**, incoerente com os blocos vizinhos; a leitura aritmeticamente coerente é 4.875–4.880 MHz e só pode ser adotada como **normalização editorial humana (seção 8, item 2), não como correção oficial**. |
| Restrições transitórias | Art. 33, XIX: "até 7 de setembro de 2028, não podem ser licenciadas estações ou consignadas radiofrequências às estações associadas aos serviços de interesse coletivo terrestres, salvo quando a operação [...] não causar interferência prejudicial às estações dos sistemas ponto a ponto associadas aos demais serviços [...] na mesma faixa ou em faixas adjacentes". Art. 33, XX (4.910–4.950 MHz): sob as Resoluções nº 469/2007, 494/2008, 495/2008 e 633/2014, nenhuma nova autorização nem prorrogação; sistemas anteriores podem operar (a) até 31/12/2024 ou pelo prazo remanescente, o que ocorrer primeiro, com os mesmos direitos das estações pelas novas condições; e (b) até 06/09/2028 ou pelo prazo remanescente, o que ocorrer primeiro, **sem causar interferência nem pedir proteção**. Art. 44-A do RUE (coordenação TDD). PDFF, Anexo VIII, item 16: em 4.950–4.990 MHz não há novas autorizações para o serviço fixo, exceto segurança pública e defesa civil (faixa adjacente, fora de D5). |
| Fonte oficial | F1 (art. 24, art. 33-XIX e XX, Tabela XIII); F2 (Anexo IV, linha 4.830–4.950 MHz; Anexo VIII, item 16). |
| Pendências | A letra do inciso XIX proíbe licenciar estações de **serviços de interesse coletivo terrestres** até 07/09/2028, salvo ausência de interferência. Se isso significa que a faixa **não** está disponível ao SMP em 09/12/2026, é interpretação regulatória a ser confirmada. Não presumir. |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** A 773 descreve o arranjo TDD para serviços terrestres de interesse coletivo devidamente destinados (art. 24, Tabela XIII, F1-PDF, p. 13–14). O PDFF inclui Móvel Pessoal na destinação da faixa (Anexo IV, F2-PDF, p. 88). O art. 33, XIX–XX, trata de licenciamento, consignação, coexistência e sistemas anteriores (F1-PDF, p. 20–21).<br>**[Análise]** Registrar as condições transitórias como metadados/diagnósticos, sem excluir registros de origem no fluxo futuro aprovado. No bloco 10, conservar o texto impresso 4.875–4.480 MHz junto da normalização editorial para 4.875–4.880 MHz (seção 8, item 2).<br>**[Não verificado]** Retificação oficial do bloco 10 e situação individual das estações. |

### D5-d. 24,25–27,90 GHz (faixa de 26 GHz)

| Item | Evidência |
|---|---|
| Serviço | 773, art. 25: "serviços de interesse coletivo terrestres devidamente destinados". PDFF, Anexo IV: as linhas 24,25–24,45, 24,45–24,65, 24,65–24,75, 24,75–25,25, 25,25–25,35, 25,35–25,5, 25,5–25,6, 25,6–27, 27–27,5 e 27,5–27,9 GHz trazem, na coluna **Destinação**, MÓVEL PESSOAL, COMUNICAÇÃO MULTIMÍDIA, LIMITADO PRIVADO e TELEFÔNICO FIXO COMUTADO (maiúsculas, primário), sendo que algumas linhas incluem também LIMITADO MÓVEL AERONÁUTICO e/ou ACESSO CONDICIONADO – Fixo por Satélite (por exemplo 24,75–25,25 e 27–27,5 GHz). "Fixo por satélite (Terra para espaço)" é atribuição da coluna **Brasil** (não é destinação de serviço terrestre). A linha 27,9–28,5 GHz **não** tem MÓVEL PESSOAL (F2-PDF, p. 113–116; ver verificação abaixo). |
| Duplexação | **TDD** (art. 25). |
| Blocos | Tabela XIV: 73 blocos de 50 MHz, nº 1 = 24,25–24,30 GHz até nº 73 = 27,85–27,90 GHz, frequência única por bloco (confere: 73 × 50 MHz = 3.650 MHz = 27,90 − 24,25 GHz). |
| Vigência | Em vigor desde 03/02/2025. |
| Condições de uso | Art. 33, XXI: nessa faixa não podem ser expedidas novas autorizações, prorrogadas as vigentes, licenciadas novas estações ou consignadas radiofrequências ligadas a serviços prestados por sistemas do serviço **fixo ponto-multiponto ou móvel** "em desacordo com as condições de uso estabelecidas no Regulamento"; sistemas anteriores seguem pelo prazo remanescente sem causar interferência nem pedir proteção. PDFF, Anexo VIII, itens 4 e 5: 27,5–27,9 GHz será autorizada **preferencialmente para redes privativas**, e sistemas terrestres de interesse coletivo ali não podem causar interferência nem pedir proteção em relação a estações de sistemas terrestres do Serviço Limitado Privado. PDFF, Anexo VII, B10.13-A: em 27,5–27,9 GHz, estações dos serviços fixo e móvel não podem pedir proteção contra interferência de estações do serviço fixo por satélite. PDFF, Anexo VII, B10.13: 24,75–25,25 GHz pelo serviço fixo por satélite (Terra para espaço) exige estações terrenas com antena de pelo menos 4,5 m, e essas estações não podem causar interferência nem pedir proteção em relação ao fixo e ao móvel. PDFF, Anexo VIII, item 19: 26,55–26,85 GHz exige coordenação prévia em municípios do Ceará (ver verificação abaixo). Art. 27 e Tabela XVI-B da 773 (e B10.12 do PDFF): HAPS usam 24,25–25,25 e 27–27,5 GHz só no sentido HAPS→solo, e 25,5–27 GHz só em enlaces de alimentação. Art. 28, § 1º: HAPS em blocos de 50 MHz **com FDD** em 22, 31 e 38 GHz (não vale para 26 GHz, que segue a Tabela XIV). |
| Fonte oficial | F1 (art. 25, 27, 33-XXI; Tabela XIV, XVI-B); F2 (Anexo IV, linhas 24,25–27,9 GHz; Anexo VII, B10.5, B10.11, B10.12, B10.13, B10.13-A; Anexo VIII, itens 4, 5 e 19). |
| Pendências | **Condições do edital do leilão de 2021 e dos termos de autorização**, que definem quem pode usar quais blocos 26 GHz e com quais obrigações, **não foram obtidas** e estão fora do escopo (seção 7). A existência da tabela não indica quais blocos estão autorizados a algum prestador. |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** Art. 25 e Tabela XIV (F1-PDF, p. 14–15): 73 blocos TDD de 50 MHz, de frequência única, restritos à área de prestação. O limite a transmissões de estações de acesso em 25,5–27 GHz consta do art. 27, § 2º (F1-PDF, p. 16), para plataformas de alta altitude. Art. 33, XXI (F1-PDF, p. 21): vedação para sistemas fixos ponto-multiponto ou móveis em desacordo com o regulamento; sistemas anteriores seguem pelo prazo remanescente nas condições do inciso. PDFF, Anexo VIII, item 19 (F2-PDF, p. 188): 26,55–26,85 GHz exige coordenação prévia com estações do SLP de exploração da Terra por satélite e pesquisa espacial em 32 municípios do Ceará. A nota B10.13-A (Anexo VII) consta do plano, mas não está entre as referências da linha 27,5–28,5 GHz do Anexo IV (p. 116).<br>**[Análise]** Registrar a coordenação de 26,55–26,85 GHz, a preferência e proteção do SLP em 27,5–27,9 GHz e demais condições como metadados/diagnósticos. A Tabela XIV dá a geometria dos candidatos, não a disponibilidade de cada bloco ou a legalidade de um registro.<br>**[Não verificado]** Edital, termos, atos SOR e requisitos técnicos específicos (fora do escopo). |

### D5-e. Banda S: 1.980–2.010 MHz / 2.170–2.200 MHz

| Item | Evidência |
|---|---|
| Blocos na 773 | **Não há tabela de blocos para a Banda S na 773.** A Tabela IX (art. 18) cobre 1.920–1.980 / 2.110–2.170 MHz (12 blocos FDD pareados de 5+5 MHz). A faixa 1.980–2.010 não aparece em nenhum artigo de canalização. |
| Serviço (PDFF) | Anexo IV, coluna **Destinação**: 1.980–2.010 MHz lista COMUNICAÇÃO MULTIMÍDIA, LIMITADO PRIVADO, MÓVEL PESSOAL e TELEFÔNICO FIXO COMUTADO (F2-PDF, p. 78); 2.170–2.182 MHz lista os mesmos quatro serviços e "Acesso Condicionado" (secundário); 2.182–2.200 MHz lista os quatro serviços (F2-PDF, p. 80). **"Móvel por Satélite" (Terra para espaço, na subida; espaço para Terra, na descida) está na coluna Brasil (atribuição), não na Destinação**; a versão anterior desta linha misturou as colunas. |
| Restrição de uso terrestre | PDFF, Anexo VIII, item 11: "O uso das faixas de frequências 1.980 – 2.010 MHz e 2.170 – 2.200 MHz por estações terrestres está limitado à implantação de infraestrutura complementar dos serviços prestados por meio de infraestrutura satelital." |
| Regras remanescentes na 773 | Art. 33, XVI: 1.980–1.990 MHz, sem novas autorizações sob a Res. 453/2006; transição "até 08/02/2024" (**já vencida**). Art. 33, XVII: 2.170–2.182 MHz, sem novas autorizações para acesso condicionado e MMDS (Res. 544/2010). |
| Contexto satelital | F3 (trecho): Consulta Pública nº 18/2023, publicada em 23/03/2023, sobre direitos de exploração de satélite na Banda S (1.980–2.010 MHz subida; 2.170–2.200 MHz descida; arranjo 30+30 MHz; proposta de blocos de 15+15 MHz por operadora). Só do trecho de busca; **o resultado da consulta e a conferência dos direitos não foram verificados**. |
| Fonte oficial | F2 (Anexo IV, linhas 1.980–2.010 e 2.170–2.200 MHz; Anexo VIII, item 11); F1 (art. 2º, § 4º do anexo; art. 18; art. 33-XVI e XVII); F3 (parcial). |
| Tratamento aprovado | **Tratar por serviço e aplicação**, conforme D5: não é par FDD terrestre de SMP definido na 773 e não entra como tal na matriz (seções 8 e 10). |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** 773: nenhuma tabela de blocos para 1.980–2.010 ou 2.170–2.200 MHz; Tabela IX (art. 18, FDD, 1.920–1.980 / 2.110–2.170 MHz) está em F1-PDF, p. 10; art. 33-XVI (1.980–1.990 MHz) e XVII (2.170–2.182 MHz) em F1-PDF, p. 20; art. 2º, § 4º do anexo (F1-PDF, p. 3): sistemas de satélite e sistemas terrestres complementares podem usar "a canalização mais adequada" à aplicação. PDFF: a 773 consta na coluna Instrumentos de 1.980–2.010 e 2.170–2.182 MHz (**mas não** de 2.182–2.200 MHz), o que **não** equivale a tabela de blocos (F2-PDF, p. 78 e 80); a faixa 2.010–2.025 MHz só destina "Telefônico Fixo Comutado" em categoria secundária (F2-PDF, p. 79). Anexo VIII, item 11 (F2-PDF, p. 187) limita o uso terrestre a "infraestrutura complementar". As linhas da faixa listam MÓVEL PESSOAL em maiúsculas (primário) na Destinação, **sem** qualquer par, offset ou largura de bloco.<br>**[Fonte, nota humana]** Seção 8, item 6: "Não tratar como SMP terrestre pareado por ausência de fontes documentais".<br>**[Análise]** A diferença aritmética 2.170 − 1.980 = 190 MHz coincide com a de 2.110−1.920 (Tabela IX), mas isso **não** é fonte para criar par. Sem tabela de blocos, sem par e com a condição de "infraestrutura complementar", **nenhuma regra sintética `CANALIZACAO-SMP` deve ser derivada** para a Banda S; a faixa pode ser preservada apenas como ocorrência observada.<br>**[Não verificado]** Consulta Pública nº 18/2023 e seu resultado (F3, só trecho de busca); qualquer direito de exploração de satélite; atos SOR citados na coluna Instrumentos. |

### D5-f. Lacuna 901–905 / 946–950 MHz (faixa de 900 MHz)

| Item | Evidência |
|---|---|
| Blocos na 773 | Tabela V (art. 12), FDD, blocos pareados: nº 1 = 898,5–901 (móvel) / 943,5–946 (base); nº 2 = 905–907,5 / 950–952,5; nº 3 = 907,5–910 / 952,5–955; nº 4 = 910–912,5 / 955–957,5; nº 5 = 912,5–915 / 957,5–960 (MHz). **Nenhum bloco cobre 901–905 MHz nem 946–950 MHz.** Os blocos 2–5 têm largura 2,5 MHz (e o § 1º exige consignação aos pares, em blocos agregados de pelo menos 5+5 MHz quando contíguos). |
| PDFF (coluna **Destinação**) | 901–902 MHz: apenas LIMITADO PRIVADO (F2-PDF, p. 67). 902–905 MHz: Radioamador (secundário) e LIMITADO PRIVADO (F2-PDF, p. 67). 946–950 MHz: AUXILIAR DE RADIODIFUSÃO E CORRELATOS e LIMITADO PRIVADO (F2-PDF, p. 68–69). **Nenhuma dessas três linhas lista MÓVEL PESSOAL nem a Res. 773 na coluna Instrumentos.** "Fixo" e "Móvel" que a versão anterior desta linha listava vêm da coluna Brasil (atribuição), não da Destinação. Por contraste, 898,5–901, 905–907,5, 907,5–915, 943,5–946, 950–952 e 952–960 MHz listam MÓVEL PESSOAL e a 773 (F2-PDF, p. 66–69). PDFF, Anexo VIII, item 8: em 943,5–946 e 952,5–960 MHz, sem novas autorizações para o serviço auxiliar de radiodifusão e correlatos. |
| Outras regras (773) | Art. 33, X: 898,5–901, 907,5–915, 943,5–946 e 952,5–960 MHz, sem novas autorizações sob a Res. 454/2006, sem prejuízo de prorrogação; sistemas anteriores até 22/12/2032 (Minas Gerais: sistemas já autorizados até 29/04/2035). Art. 33, XI (905–907,5 MHz) e XII e XIII (950–952 e 952–952,5 MHz): regras para SLP e serviço auxiliar de radiodifusão. |
| Conclusão | A lacuna **é consequência do arranjo normativo** (não há bloco previsto), não um defeito da CSV. Não há fundamento nas fontes lidas para criar pares ou blocos em 901–905 / 946–950 MHz. |
| Fonte oficial | F1 (art. 12, Tabela V, art. 33-X a XIII); F2 (Anexo IV, linhas 898,5–960 MHz; Anexo VIII, item 8). |
| Verificação nos PDFs locais (09/12/2026) | **[Fonte]** Art. 12 e Tabela V (F1-PDF, p. 7–8): 5 blocos FDD pareados; a Tabela V não cobre 901–905 nem 946–950 MHz. O art. 33, X–XIII (F1-PDF, p. 19) trata da situação dos sistemas anteriores e de outros serviços nas subfaixas vizinhas (resumo na linha "Outras regras (773)" acima). O PDFF não destina MÓVEL PESSOAL a 901–902, 902–905 e 946–950 MHz (F2-PDF, p. 67–69).<br>**[Fonte, nota humana]** Seção 8, item 6 (sobre a Banda S; a lacuna de 900 MHz não tem nota própria): "Não tratar como SMP terrestre pareado por ausência de fontes documentais".<br>**[Análise]** Os dois documentos locais concordam: a lacuna é de **ausência de bloco/destinação de SMP**, não de omissão do CSV. Qualquer par sintético para 901–905 / 946–950 MHz seria invenção do revisor sem apoio textual. **Nenhuma regra `CANALIZACAO-SMP` deve ser criada para essas subfaixas**; ocorrências observadas nelas devem ser preservadas como evidência primária do banco, sem rótulo de canal.<br>**[Não verificado]** Atos SOR e demais documentos que o PDFF cita na coluna Instrumentos; eventual regra mais recente fora dos dois PDFs. |

## 5. Outros trechos da 773 relevantes para modelagem

| Tema | Evidência |
|---|---|
| Blocos agregados | Art. 4º: canais ou blocos das tabelas podem ser usados de forma agregada, respeitado o limite inferior do primeiro bloco e o superior do último. |
| FDD exige pares | Arts. 12, 15 e 18: subfaixas FDD consignadas aos pares, com os sentidos de base e de móvel vinculados ao mesmo bloco. |
| TDD sem par | Arts. 13, 16, 19, 23, 24 e 25: as tabelas TDD trazem **uma única coluna** de frequência para móvel e base. |
| Exceção de uso | Art. 29: em casos excepcionais, com fundamentação técnica aprovada pela superintendência, podem ser autorizados TDD em blocos FDD e sentidos diversos. Não gera regra geral. |
| Atos de requisitos | Art. 2º, § 1º: limites de potência e outras condições técnicas e operacionais são definidos por ato da superintendência. Ver pendências. |
| Estações repetidoras | Arts. 12, 15 e 18 (§ 2º): repetidoras usam o sentido de transmissão da estação base. |
| Plataformas de alta altitude (HIBS/HAPS) | Art. 27 e Tabelas XVI-A, XVI-B: HIBS e HAPS usam os mesmos arranjos das faixas terrestres. |

### 5.1. Conferência da CSV legada

Na [CSV legada](../../extracao/datasources/arquivos/canalizacao_smp.csv),
**211 das 217 linhas** coincidem em limites e sentidos com os arranjos
terrestres da 773 abaixo. As seis restantes estendem o offset de +190 MHz
à Banda S, sem par terrestre correspondente (D5-e). Em TDD, a CSV repete a
frequência nas duas colunas; isso representa um bloco, não um par.
A destinação de Móvel Pessoal no PDFF é evidência separada e não amplia os
limites das tabelas da 773 nem comprova autorização.

| Blocos da CSV (MHz; móvel / base em FDD) | Arranjo e blocos na 773 | Destinação SMP e ressalvas do PDFF |
|---|---|---|
| 451–458 / 461–468 | 70 FDD de 100 kHz, art. 9º e Tabela II; transições do art. 33, III–VI | F2-PDF, p. 60–63; preferência para redes privativas e proteção do SLP terrestre (itens 4–5, p. 186). |
| 703–748 / 758–803 | 9 FDD de 5 MHz por enlace, art. 10 e Tabela III | F2-PDF, p. 64. A destinação também aparece em 748–758 MHz, sem bloco na Tabela III. |
| 819–849 / 864–894 | 6 FDD de 5 MHz por enlace, art. 11 e Tabela IV; transições do art. 33, VII–IX | F2-PDF, p. 65–66. |
| 898,5–901 / 943,5–946 e 905–915 / 950–960 | 5 FDD de 2,5 MHz por enlace, art. 12 e Tabela V; agregação mínima de 5+5 MHz quando contíguos | F2-PDF, p. 66–69; itens 7–8, p. 186. Não unir através da lacuna (D5-f). |
| 1.710–1.785 / 1.805–1.880 | 15 FDD de 5 MHz por enlace, art. 15 e Tabela VII; transição do art. 33, XV | F2-PDF, p. 77. |
| 1.920–1.980 / 2.110–2.170 | 12 FDD de 5 MHz por enlace, art. 18 e Tabela IX | F2-PDF, p. 78–80; não estender à Banda S (item 11, p. 187). |
| 2.300–2.400 | 20 TDD de 5 MHz, art. 19 e Tabela X | F2-PDF, p. 81; 2.390–2.400 MHz tem preferência para redes privativas e proteção do SLP terrestre (itens 4–5, p. 186). |
| 2.500–2.570 / 2.620–2.690 e 2.570–2.620 | 14 FDD de 5 MHz por enlace e 10 TDD de 5 MHz, art. 20 e Tabela XI-A; guarda para TDD e condições de MMDS nos arts. 21–22 | F2-PDF, p. 82–84; manter FDD e TDD distintos. |
| 3.300–3.800 | 50 TDD de 10 MHz, art. 23 e Tabela XII; transição de 3.300–3.600 MHz (art. 33, XVIII) | F2-PDF, p. 85–87; 3.700–3.800 MHz tem preferência para redes privativas e proteção do SLP terrestre (itens 4–5, p. 186). |

## 6. Rastreamento de datas e vigências citadas

| Data | Evento | Fonte |
|---|---|---|
| 16/01/2025 | Data da Res. 773 (assinatura eletrônica do Presidente em 21/01/2025; Boletim de Serviço Eletrônico e DOU de 22/01/2025, seção 1, p. 88) | F1; F1-PDF, p. 1–2 |
| 03/02/2025 | Entrada em vigor da 773 | F1, art. 4º da Resolução |
| 08/02/2024 | Fim de transição art. 33-XVI (1.880–1.885, 1.895–1.920, 1.980–1.990 MHz); **já vencida** | F1, art. 33-XVI |
| 31/12/2024 | Fim de 4.910–4.950 MHz, letra (a), art. 33-XX; **já vencida** | F1, art. 33-XX |
| 29/11/2028 | Sistemas anteriores em 824–849/869–894 MHz (art. 33-IX) e 809–824/854–869 MHz (VII e VIII); fora do escopo de D5 | F1 |
| 06/09/2028 | Fim da transição art. 33-XX(b), 4.910–4.950 MHz | F1 |
| 07/09/2028 | Fim da vedação de licenciamento/consignação em 4.830–4.950 MHz, art. 33-XIX | F1 |
| 22/12/2032; 29/04/2035 (MG) | Sistemas anteriores em 898,5–901, 907,5–915, 943,5–946, 952,5–960 MHz (art. 33-X) e 1.710–1.785/1.805–1.880 MHz (XV) | F1 |
| 13/07/2026 | DOU do PDFF aprovado pela Res. 789. O art. 5º da Resolução diz que ela entra em vigor 30 dias após a publicação (F2-PDF, p. 5). **A data exata de vigência não foi confirmada**; **[Análise]** inferência aritmética: por volta de 12/08/2026. | F2, art. 5º; F2-PDF, p. 5 |
| 02/07/2026 e 06/07/2026 | Reunião nº 955 do Conselho Diretor (02/07/2026) e data da Resolução Anatel nº 789 (06/07/2026); publicação no portal em 13/07/2026 | F2-PDF, p. 1 |
| 01/10/2026 | "Atualização mais recente" do portal para a Res. 789/PDFF, conforme o cabeçalho da impressão local. O PDF local **não** traz, por si, um registro de alterações posteriores a essa data. | F2-PDF, p. 1 |
| 12/11/2026 | "Atualização mais recente" registrada para a página F1 (HTML) na versão anterior deste documento | F1 (HTML); não reaberta |
| 02/12/2026 | Data de exportação/impressão dos dois PDFs locais (773: 11:06) | F1-PDF e F2-PDF, cabeçalhos |
| 09/12/2026 | Data de revisão informada pelo responsável pela revisão desta matriz; **os PDFs de 02/12/2026 não certificam o estado normativo nessa data posterior** | Instrução de revisão (não é fonte normativa) |
| 14/10/2026 | Res. 792/2026 revoga o art. 3º da Resolução 773 (que revogava a Res. 757/2022), **segundo a anotação da página F1 (HTML)**; o F1-PDF não traz essa marca (seção 2.1). O efeito sobre a 757 e qualquer outro efeito da 792 não foram analisados aqui | F1 (HTML), art. 3º da Resolução |

## 7. Individuais e pendências de atos

- **Atos SOR do PDFF (nº 915/24, 926/24, 2962/21, 3543/21, 3544/21, 9523/21,
  16539/23, 17542/23, 5171/23):** aparecem nas linhas de destinação do PDFF
  (F2). **Não foram lidos**, e a associação ato↔serviço **não é definida pela estrutura do PDFF**: a coluna Instrumentos é informativa e por linha de faixa, não por serviço (ver 2.2).
  Revisão: Os atos específicos são serão considerados nessa análise, a consequência de dado ato será a atribuição para dada entidade de alguma subfaixa de frequência, isso irá aparecer na base de dados quando for executada a query específica. As faixas e requisitos permissíveis descritos na 773 e PDFF devem ser suficientes. O objetivo da presente base, especificamente dos registros "sintéticos" identificados como "CANALIZAÇÃO-SMP" é enumerar possíveis faixas licenciáveis, adicionalmente às licenciadas de fato. Isso servirá de base para auxiliar a fiscalização na identificação de
  emissões em campo, a identificação como "CANALIZAÇÃO-SMP" dará ao fiscal base para ele consultar um Ato específico.
- **Atos de requisitos técnicos e operacionais** (art. 2º, § 1º da 773): não
  localizados nesta pesquisa.
  Revisão: Mesma consideração anterior, o conteúdo dos atos não farão parte do escopo, pelo menos do momento, da presente biblioteca, somente a canalização do serviço e a análise do que a base retorna
- **Edital do leilão 5G e termos de autorização** (26 GHz e 3,5 GHz): não
  obtidos.
  Revisão: O texto consolidado da 773 e 789 (PDFF) foram baixados e estão disponíveis localmente para atualização normativa, os atos e termos de autorização específicos não serão considerados aqui.
- **Resolução 792/2026 e demais atos posteriores à 773** que alterem o anexo:
  não lidos.
  Revisão: Pode apenas considerar ambas as resoluções compiladas 773 e 789
- **Autorizações individuais:** nenhuma foi consultada, e nada aqui as pressupõe.
  Revisão: Essa informação será retornada ao consultar o banco e será o item de entrada para o processamento.

### 7.1. Efeito das revisões acima sobre o escopo desta matriz (verificação de 09/12/2026)

- **[Fonte]** As cinco revisões da seção 7 são anotações humanas, sem nome, data
  de decisão nem indicação de aprovação formal. **Não constituem a "revisão
  técnica/regulatória humana explícita"** exigida pelo critério 5 de SMP-02.
- **[Análise]** Escopo efetivamente adotado (por decisão registrada nessas
  revisões): (a) o conteúdo normativo da matriz vem **somente** da 773 e do
  PDFF; (b) **atos SOR individuais, atos de requisitos técnicos, edital,
  termos de autorização e autorizações individuais ficam fora**; (c) o registro
  observado no banco é a **entrada** do processamento e não é validado contra
  este texto; (d) os registros sintéticos `CANALIZACAO-SMP` (grafados
  "CANALIZAÇÃO-SMP" nas revisões; o identificador no código é
  `CANALIZACAO-SMP`, `extracao/datasources/smp.py:250`) servem para enumerar
  canais candidatos, com o ato específico a ser consultado pelo fiscal.
- **[Análise]** Com o aceite da matriz (seção 10), a ausência dos atos SOR e
  dos requisitos técnicos específicos permanece uma limitação do escopo, não
  um bloqueador.
- **[Não verificado]** O estado atual da 792/2026 e de qualquer ato posterior à
  773 e ao PDFF. As revisões chamam os dois PDFs de "compilados"; o PDF da 773 é
  impressão da publicação original (seção 2.1), e o PDFF é impressão do portal
  com a ressalva "Este texto não substitui o publicado no DOU".

## 8. Inconsistências e dúvidas para a revisão humana

1. **Tabela VI x art. 13.** O art. 13 cita a subfaixa 1.427–1.518 MHz, mas o
   último bloco da Tabela VI termina em 1.517 MHz (18 blocos de 5 MHz cobrem
   1.427–1.517 MHz; sobra 1 MHz). Decidir se 1.517–1.518 MHz é bloco, guarda
   ou omissão.
   Revisão: Dada a omissão, não considerar como um bloco

   **Verificação (09/12/2026):**

   - **[Fonte]** O art. 13 cita 1.427–1.518 MHz; a Tabela VI tem 18 blocos de
     5 MHz, de 1.427–1.432 a 1.512–1.517 MHz (F1-PDF, p. 8). No PDFF há uma
     linha de destinação 1.492–1.518 MHz (F2-PDF, p. 72), mas os itens 4 e 5 do
     Anexo VIII citam 1.487–1.517 MHz (F2-PDF, p. 186). Nenhum dos dois define
     bloco, guarda ou canal para 1.517–1.518 MHz.
   - **[Análise]** O tratamento humano ("não considerar como um bloco") é
     **compatível com o texto** no sentido de que não existe bloco definido. O
     texto, porém, **não** classifica 1.517–1.518 MHz como "guarda", e esta
     matriz também não o faz. Efeito para o fluxo futuro: nenhum registro
     sintético para 1.517–1.518 MHz; ocorrência **observada** nessa subfaixa não
     é descartada por isso (seção 8.1). Trata-se de **tratamento editorial do
     revisor** sobre uma omissão do texto, não de correção da norma.
   - **[Não verificado]** Se existe ato (fora dos dois PDFs) que trate
     1.517–1.518 MHz.

2. **Erro tipográfico** no bloco 10 da Tabela XIII ("4.875 a 4.480").
   Revisão: Erro tipográfico, considere "4.875 a 4880"

   **Verificação (09/12/2026):**

   - **[Fonte]** O texto impresso do bloco 10 é "4.875 a 4.480" (F1-PDF,
     p. 14). O bloco 9 é "4.870 a 4.875" e o bloco 11 é "4.880 a 4.885". O
     PDFF não reproduz a Tabela XIII, então não há segunda fonte local para
     comparar. O PDF local não traz nota de retificação.
   - **[Análise]** "4.875 a 4.880" é a leitura **aritmeticamente coerente** (24
     blocos de 5 MHz contíguos cobrem 4.830–4.950 MHz). Ela deve ser tratada como
     **normalização editorial humana, inferida**, e **não** como correção
     oficial. No dado derivado (SMP-03), recomenda-se guardar o texto original
     ("4.875 a 4.480") e o valor normalizado (4.875–4.880) com essa marca de
     origem. A nota humana grafa "4.875 a 4880", sem o separador de milhar;
     interpretei como 4.880 MHz.
   - **[Não verificado]** Se a Anatel publicou retificação; a Tabela XIII em
     qualquer versão posterior da 773.

3. **Art. 33-XVI x Tabela VIII-A.** O inciso XVI veda novas autorizações em
   1.895–1.920 MHz (Res. 453/2006) com transição até 08/02/2024, enquanto a
   Tabela VIII-A define blocos TDD em 1.890–1.910 MHz. Entender qual condição
   vale para 1.895–1.910 MHz hoje. Não presumir.
   Revisão: Vale a tabele VIII-A

   **Verificação (09/12/2026):**

   - **[Fonte]** Art. 16 e Tabela VIII-A: blocos TDD de 5 MHz em
     1.890–1.910 MHz (F1-PDF, p. 9). Art. 33-XVI (F1-PDF, p. 20): vedação de
     novas autorizações e prorrogações em 1.880–1.885, 1.895–1.920 e
     1.980–1.990 MHz "sob as condições de uso estabelecidas na Resolução nº
     453/2006, sem prejuízo do licenciamento ou das consignações associados à
     prestação do serviço"; sistemas anteriores até 08/02/2024 ou prazo
     remanescente, o que ocorrer primeiro (já vencido em 09/12/2026).
   - **[Análise]** A nota "Vale a Tabela VIII-A" é **compatível** com o texto: o
     art. 16 é a norma atual de canalização, e o inciso XVI é redigido como
     vedação "sob as condições" do regime anterior (Res. 453/2006), mesmo padrão
     dos incisos IX, X, XIV e XV. **Esta matriz não conclui sobre a legalidade
     de qualquer autorização individual de 1.895–1.910 MHz**: só registra que,
     para enumerar canais candidatos, o parâmetro vigente é a Tabela VIII-A, e
     que o art. 33-XVI e a data de transição vencida ficam como
     metadado/diagnóstico.
   - **[Não verificado]** Interpretação oficial da Anatel sobre a relação entre
     o art. 16 e o art. 33-XVI; qualquer ato posterior.

4. **Art. 33-XIX (4.830–4.950 MHz)**: a vedação de licenciamento até
   07/09/2028 e sua exceção. Definir a leitura aplicável a SMP em 30/11/2026.
   Revisão: Essa "vedação" não cabe nesse pipeline de dados, caso haja algum registro
   licenciado considerar que houve algum ato que o autorizou, não é função do pipeline atual de
   "vedar" alguma autorização existente em banco.

   **Verificação (09/12/2026):**

   - **[Fonte]** Art. 33-XIX (F1-PDF, p. 20): "até 7 de setembro de 2028, não
     podem ser licenciadas estações ou consignadas radiofrequências às estações
     associadas aos serviços de interesse coletivo terrestres, salvo quando a
     operação [...] não causar interferência prejudicial às estações dos sistemas
     ponto a ponto [...]". Art. 33-XX (F1-PDF, p. 20–21): 4.910–4.950 MHz, com
     transição (a) até 31/12/2024 (vencida) e (b) até 06/09/2028. O PDFF
     destina MÓVEL PESSOAL em primário a 4.830–4.950 MHz (F2-PDF, p. 88) e **não
     tem** item do Anexo VIII para essa faixa.
   - **[Análise]** A nota humana é **coerente com o escopo do fluxo**: o XIX/XX
     é uma condição temporal e de coexistência, e deve ficar como
     **metadado/diagnóstico** (data-limite, exceção de não interferência com
     sistemas ponto a ponto), **sem excluir** registro observado. Esta matriz
     **não responde** se o SMP pode ser licenciado hoje em 4,9 GHz; essa
     pergunta deixa de ser necessária para o fluxo, mas continua sem resposta regulatória nesta matriz.
   - **[Não verificado]** Atos de coordenação com sistemas ponto a ponto e
     qualquer norma posterior ao PDF de 773.

5. **PDFF x 773 em 26 GHz.** O PDFF lista Móvel Pessoal e Comunicação
   Multimídia e várias linhas parciais; a preferência por redes privativas em
   27,5–27,9 GHz (notas 4 e 5) pode limitar o uso por serviços de interesse
   coletivo nesse trecho. Decidir como a matriz representa isso.
   Revisão: Caso haja alguma ocorrência em banco, considerar legítima pressupondo que
   houve algum ato administrativo autorizando o registro. A presente revisão visa relaxar critérios considerados "proibitivos"
   e deixará a ocorrência do registro em banco como fonte de verdade primária, somente "registrando" registros potencialmente problemáticos mas não mais os excluindo.

   **Verificação (09/12/2026):**

   - **[Fonte]** As "notas 4 e 5" do texto acima são **itens 4 e 5 do Anexo VIII
     do PDFF** (F2-PDF, p. 186): 27,5–27,9 GHz (entre outras faixas) "serão
     autorizadas preferencialmente para uso por redes privativas", e sistemas
     terrestres de interesse coletivo "não podem causar interferência prejudicial
     nem reivindicar proteção" em relação ao Serviço Limitado Privado. Outras
     condições do PDFF: item 19 (26,55–26,85 GHz, coordenação prévia no Ceará;
     F2-PDF, p. 188), B10.12, B10.13, B10.13-A e B10.11 (Anexo VII,
     F2-PDF, p. 185). Da 773: art. 25 **sem parágrafos** (F1-PDF, p. 14), art.
     27, § 2º (F1-PDF, p. 16) e art. 33-XXI (F1-PDF, p. 21). **Não existe
     restrição temporal para 26 GHz** nos dois PDFs além do prazo remanescente
     dos sistemas anteriores (art. 33-XXI).
   - **[Análise]** "Preferencialmente" não é vedação; o item 19 é
     condição de coordenação por região; B10.x e o art. 27 tratam de HAPS ou de
     proteção contra o serviço por satélite; o art. 33-XXI refere-se a serviços
     "em desacordo com as condições de uso estabelecidas no Regulamento". A nota humana
     (relaxar critérios "proibitivos", manter a ocorrência no banco como fonte de
     verdade primária e só registrar as potencialmente problemáticas) **é
     compatível** com tratar todos esses pontos como **metadados/diagnósticos**,
     nunca como filtro de exclusão. Esta matriz não afirma que qualquer
     ocorrência esteja autorizada.
   - **[Não verificado]** Edital, termos e atos SOR (fora do escopo).
     O limite para transmissões de estações de acesso em 25,5–27 GHz vem do
     art. 27, § 2º, e diz respeito a plataformas de alta altitude, não a
     todo uso do arranjo TDD do art. 25.

6. **Banda S.** Falta uma fonte oficial lida para os direitos satelitais
   efetivos (F3 só por trecho). Não tratar como SMP terrestre pareado.
   Revisão: Não tratar como SMP terrestre pareado por ausência de fontes documentais

   **Verificação (09/12/2026):**

   - **[Fonte]** Em 1.980–2.010 MHz e 2.170–2.200 MHz: a 773 não tem tabela de
     blocos (a Tabela IX, FDD, é de 1.920–1.980 / 2.110–2.170 MHz; F1-PDF,
     p. 10); o PDFF limita o uso terrestre a "infraestrutura complementar"
     (Anexo VIII, item 11; F2-PDF, p. 187); o art. 2º, § 4º do anexo admite a
     "canalização mais adequada" para satélite e sistemas terrestres
     complementares (F1-PDF, p. 3). A lacuna 901–905 / 946–950 MHz: Tabela V sem
     bloco (F1-PDF, p. 7–8) e linhas do PDFF sem MÓVEL PESSOAL (F2-PDF,
     p. 67–69).
   - **[Análise]** A nota é **consistente** com as duas fontes: não há texto que
     defina par, offset ou largura de bloco. A coincidência aritmética de 190 MHz
     entre 1.980 e 2.170 (mesmo offset da Tabela IX) **não é fonte**. A nota trata
     só da Banda S; a lacuna de 900 MHz segue o mesmo critério (sem par sem
     fonte), conforme a elegibilidade aceita na seção 10. Nenhuma regra
     sintética para essas faixas.
   - **[Não verificado]** F3 (Consulta Pública nº 18/2023), direitos de
     exploração de satélite e atos SOR citados na coluna Instrumentos.

7. **Compilação.** Confirmar com o texto compilado oficial (opção "Ativar
   Texto Compilado" da Anatel) e com o DOU se o anexo da 773 sofreu
   alterações que a página F1 não destaca.
   Revisão: Texto compilado disponível em PDF em /code/rfdatahub/docs/research/Resolução_773_Regulamento_de_Uso_do_Espectro.pdf

   **Verificação (09/12/2026):**

   - **[Fonte]** F1-PDF é a impressão do documento SEI 13155201 (publicação
     original: Boletim de Serviço Eletrônico e DOU de 22/01/2025), exportada em
     02/12/2026; o art. 3º da Resolução está sem anotação (F1-PDF, p. 1–2). O
     texto extraído não contém "compilado", "consolidado" nem "Redação dada".
     A página F1 (HTML) da versão anterior deste documento marcava o art. 3º como
     revogado pela 792/2026 (seção 2.1). F2-PDF é impressão do portal, com
     "Este texto não substitui o publicado no DOU" (F2-PDF, p. 1).
   - **[Fonte, aceite humano]** A conferência da versão compilada da 773 na
     fonte oficial foi registrada pelo revisor na seção 10. A análise
     automatizada não foi repetida no portal (seção 2.1).
   - **[Não verificado]** Qualquer alteração do anexo da 773 por ato posterior
     (inclusive a 792). Esta sessão não conseguiu reabrir as páginas da Anatel
     (resolução de DNS privada bloqueada, sem tentativa de contorno).

8. **PDFF.** Conferir no PDF oficial/ePDFF a associação serviço↔ato das linhas
   citadas.
   REvisão: PDF compilado oficial em /code/rfdatahub/docs/research/Resolução_789_PDFF.pdf

   **Verificação (09/12/2026):**

   - **[Fonte]** F2-PDF é a impressão do portal (p. 1). No Anexo IV, os
     "Instrumentos" são uma coluna por **linha de faixa**, sem vínculo com cada
     serviço da linha, e têm "conteúdo meramente informativo", sem força
     normativa (PDFF, anexo, art. 8º; F2-PDF, p. 6). Os instrumentos são
     ordenados por hierarquia e depois por data (art. 9º, § 3º; F2-PDF, p. 6).
   - **[Análise]** A associação serviço↔ato **não é definida pelo PDFF** e,
     portanto, **não pode ser recuperada** por esta verificação; a dúvida deixa
     de ser necessária **se** os atos SOR permanecerem fora do escopo (seção 7.1).
     Se algum dia forem incluídos, será preciso lê-los (a coluna não bastará).
   - **[Não verificado]** O ePDFF e os atos SOR.

### 8.1. Registro observado como evidência primária x certificação de autorização

- **[Fonte]** As revisões das seções 7 e 8 dizem que o registro presente no banco
  deve ser considerado "legítim[o] pressupondo que houve algum ato
  administrativo autorizando o registro", permanecendo como "fonte de verdade
  primária" (notas humanas dos itens 4 e 5 da seção 8, sobre 4,9 GHz e 26 GHz), e que os
  registros sintéticos `CANALIZAÇÃO-SMP` servem para "enumerar possíveis
  faixas licenciáveis, adicionalmente às licenciadas de fato", dando ao fiscal
  base para consultar o ato específico (nota humana da seção 7). O documento
  `docs/prd-canalizacao-smp.md` (versão do worktree, linhas ~38–42, ~193–199 e
  ~243–248) diz que as restrições servem a diagnóstico, não a excluir
  ocorrências; que linhas `CANALIZACAO-SMP` são "possibilidades de canalização"
  e "não registros de licença"; e que nenhuma frequência ou estação deve ser
  marcada como autorizada apenas por constar da matriz.
- **[Análise]** A presunção de legitimidade é uma **premissa operacional
  declarada pelo revisor** para não descartar dados; **não foi verificada** nesta
  matriz e não é uma conclusão jurídica. Distinção a manter em qualquer
  derivação a partir desta matriz: (1) **preservar** o registro observado como
  evidência de **o que a base informa**; (2) **não certificar** que a ocorrência
  é autorizada, regular ou conforme (nem o contrário); (3) as condições dos
  PDFs (preferência, coordenação, restrições temporais, segmentos) viram
  **atributos/diagnósticos** associados ao registro ou ao bloco, nunca critério
  de descarte; (4) um canal sintético `CANALIZACAO-SMP` é um **candidato** de
  canal e um **auxílio de consulta**: não implica direito de uso por nenhuma
  prestadora (as tabelas dos arts. 13, 16, 24 e 25 da 773 são "restrit[a]s à
  respectiva área de prestação"; F1-PDF, p. 8, 9, 13 e 14).
  Esta matriz **não altera executáveis nem o comportamento legado**.
- **[Não verificado]** A semântica do campo `Fonte` no código existente além do
  que consta do PRD: o identificador `CANALIZACAO-SMP` é atribuído em
  `extracao/datasources/smp.py:250`; não analisei o restante do módulo.

### 8.2. Limites de elegibilidade para regras sintéticas

| Faixa | Base textual nos PDFs | Há base para catalogar blocos candidatos? | Fica como diagnóstico (não exclui) |
|---|---|---|---|
| 1.427–1.517 MHz | Tabela VI: 18 blocos TDD de 5 MHz, coluna única (F1-PDF, p. 8) | **Sim**, 18 candidatos de frequência única. O suplemento FDD do art. 14 é só um atributo de enlace único, **sem par e sem offset**; o texto não diz qual sentido vale para qual bloco | Art. 33-XIV; Anexo VIII itens 4, 5, 9 e 10 |
| 1.517–1.518 MHz | Nenhuma tabela | **Não** (nota humana 1) | Linha PDFF 1.492–1.518 MHz |
| 1.890–1.910 MHz | Tabela VIII-A: 4 blocos TDD (F1-PDF, p. 9) | **Sim**, 4 candidatos (nota humana 3) | Art. 33-XVI (transição vencida); itens 4 e 5 (1.900–1.910 MHz) |
| 4.830–4.950 MHz | Tabela XIII: 24 blocos TDD (F1-PDF, p. 13–14) | **Sim**, 23 blocos com limites coerentes e o bloco 10 com normalização editorial aceita (seção 10), preservando o texto original | Art. 33-XIX e XX |
| 24,25–27,90 GHz | Tabela XIV: 73 blocos TDD de 50 MHz (F1-PDF, p. 14–15) | **Sim**, 73 candidatos, TDD, sem par | Itens 4, 5 e 19; B10.12, B10.13, B10.13-A; art. 27; art. 33-XXI |
| Banda S (1.980–2.010 / 2.170–2.200 MHz) | Nenhuma tabela de blocos; item 11 do Anexo VIII | **Não** | Item 11; art. 2º, § 4º do anexo |
| 901–905 e 946–950 MHz | Tabela V não cobre; PDFF sem MÓVEL PESSOAL | **Não** | — |
| Exceções do art. 29 | Excepcional, por fundamentação técnica aprovada | **Não**: não gera regra geral | — |

As faixas já representadas na CSV estão na seção 5.1. O aceite deste
catálogo não determina a geração de linhas na saída, que depende das
regras de inferência do SMP-05. Em 1.427–1.517 MHz, o suplemento FDD não
acrescenta outro bloco ao catálogo nem cria um par.

## 9. Limitações

- Planalto não foi consultado: as referências a Lei 9.472/1997 e ao Decreto
  nº 2.338/1997 aparecem só como citadas nos considerandos da 773.
- A página F3 (gov.br) não pôde ser aberta por automação; usei apenas o
  trecho indexado por busca. O conteúdo **não foi verificado diretamente**.
- Não consultei o DOU. Não consultei sistemas de licenciamento da Anatel.
- Nesta sessão de revisão (09/12/2026), o acesso web às páginas da Anatel
  esteve bloqueado por resolução de DNS privada e **não foi contornado**:
  a página F1 (HTML) não foi reaberta, e as afirmações sobre ela (em especial a
  revogação do art. 3º da Resolução pela 792) vêm da anotação registrada na
  versão anterior desta matriz.
- Leitura nos PDFs locais (seção 2): **F1-PDF** (773, 21 páginas) lido por
  inteiro; **F2-PDF** (PDFF, 188 páginas) lido apenas nas partes pertinentes: as
  regras gerais do anexo (arts. 6º a 10, p. 5–7), as linhas do Anexo IV de
  900 MHz, 1,5 GHz, 1,9 GHz, Banda S, 4,9 GHz e 26 GHz (p. 66–69, 71–72, 77–80,
  88, 113–116), o Anexo VII (p. 184–185) e o Anexo VIII (p. 185–188). O restante
  do PDFF não foi lido.
- A extração textual do PDFF com `pdftotext -layout` recupera as quatro colunas
  (seção 2.2); conferi as linhas citadas por essa extração, mas **não por
  inspeção visual** das imagens das páginas.
- **Proveniência da 773**: o F1-PDF é a impressão do documento SEI original
  (seção 2.1), sem marcação de alterações. Ele **não** prova que o texto seja a
  versão consolidada vigente em 09/12/2026; as datas de exportação (02/12/2026)
  e de atualização do PDFF (01/10/2026) também não certificam a situação na data
  da revisão.
- A 792 e atos posteriores, atos SOR, requisitos técnicos, editais, termos e
  licenças individuais **não foram lidos** (escopo da seção 7.1); a coluna
  Instrumentos do PDFF não permite associar atos a serviços (seção 8, item 8).
- As decisões de não catalogar 1.517–1.518 MHz e de normalizar o bloco 10 de
  4,9 GHz foram aceitas para a matriz (seção 10); não são correções oficiais.
- Esta matriz não define a política de implementação (executáveis, esquemas,
  testes, publicação): isso fica fora de SMP-02 e depende de SMP-03.

## 10. Registro de aceite técnico/regulatório

Os dois aceites abaixo registram a conferência humana da fonte compilada e a
aprovação da matriz geral, encerrando a verificação manual do SMP-02. O
SMP-03 pode prosseguir como etapa separada; nenhum arranjo foi publicado ou
ativado.

1. **Conferência humana da fonte compilada da 773.** Referência aceita para a
   matriz: F1-PDF (SEI 13155201, exportado em 02/12/2026). A conferência
   oficial é atestada pelo revisor; a diferença de anotação do art. 3º
   permanece documentada na seção 2.1.
   Revisão Humana: Não há texto distinto adicional no compilado. O PDF é exatamente a saída do texto compilado na fonte oficial. Aceita do Revisor: Ronaldo S.A. Batista 09/12/2026 15:08
2. **Aceite técnico/regulatório da matriz.** Escopo deste item: normalização
   editorial do bloco 10 de 4,9 GHz, elegibilidade dos blocos candidatos e
   uso das restrições para diagnóstico (seções 8.1–8.2).
   Revisão Humana: Aceite do Revisor Ronaldo S.A. Batista 09/12/2026 15:11

Atos SOR, requisitos técnicos específicos, editais, termos de autorização e
direitos de exploração satelital não bloqueiam a matriz geral no escopo do
SMP-02. Esta pesquisa não constitui parecer sobre licença.
