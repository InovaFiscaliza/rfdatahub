# Ralph loop — Canalização e qualidade dos dados do SMP

Cada iteração executa **uma história** do PRD e então para.

## Protocolo

1. Leia `ralph/prd.json` e a história correspondente em
   `docs/prd-canalizacao-smp.md`. Consulte
   `docs/research/analise-canalizacao-smp-2026.md` para questões regulatórias
   ou interpretação dos dados. `ralph/progress.txt` contém histórico do
   projeto anterior: verifique padrões e resultados no código atual antes de
   reutilizá-los.
2. Se todas as histórias têm `passes: true`, responda
   `<promise>COMPLETE</promise>` e pare. Caso contrário, selecione a história
   de menor `priority` com `passes: false` cujas `dependsOn` estejam
   concluídas. Se não houver história elegível, registre o bloqueio e pare.
3. Execute apenas a história selecionada. Preserve as alterações existentes
   do usuário e os contratos legados definidos no PRD.
4. Execute os comandos de `verify` e confira todos os critérios de aceitação.
   Entradas iniciadas por `MANUAL:` são verificações ou aprovações humanas,
   não comandos. Registre a evidência; não infira aprovação. Se faltar uma
   fonte, decisão ou aprovação exigida, mantenha `passes: false`, registre o
   bloqueio em `notes` e `ralph/progress.txt`, solicite orientação e pare.
5. Se os critérios e verificações passarem, marque `passes: true` e acrescente
   uma entrada curta ao `ralph/progress.txt` com mudanças, arquivos e
   resultados. Inclua no stage apenas as alterações da história; se não for
   possível separá-las de alterações preexistentes, solicite orientação.
   Faça um commit `<type>(<scope>): <ticket id> <title>` com o trailer
   `Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`.
   Pare após o commit.
6. Se uma verificação falhar e não for possível corrigi-la nesta iteração,
   mantenha `passes: false`, registre o bloqueio em `notes` e
   `ralph/progress.txt` e pare.

## Guardrails

- Módulos `extracao/**/*.py` são a fonte de verdade; os notebooks são
  documentação. Preserve os módulos ao sincronizar documentação e não execute
  exportação que os sobrescreva.
- Use `.venv/bin/python` e `unittest`. Compare falhas com a linha de base
  observada na execução, em vez de presumir que falhas históricas persistem.
- Confira a disponibilidade de caches antes de usá-los; registre bloqueios.
  Não presuma acesso a MongoDB ou SQL Server. Não comite arquivos Parquet
  nem baselines.
- Preserve por padrão os resultados agrupados e `full`. Regras ou políticas
  novas são opt-in até aprovação explícita; o comparador agrupado existente
  não substitui a comparação independente do modo `full`.
- `Base.register_log` altera o DataFrame recebido; use cópias independentes
  entre os fluxos. Preserve o tratamento centralizado de Copy-on-Write em
  `extracao/__init__.py`.
- Classificações operacionais, datas e status não comprovam a validade de
  licenças individuais. Não presuma autorização, inversão de Tx/Rx ou
  localização real de terminais inferidos.
- Preserve dados originais e rastreabilidade; divulgue somente resultados
  agregados sem identificadores individuais. Não publique resultados nem
  altere a base de origem sem autorização explícita.
