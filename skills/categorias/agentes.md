# Agentes e automação

[Guia do agente](../SKILL.md) · [Famílias](../../docs/fusoes.md) · 106 skills · 16 tarefas

Use `iterative-retrieval` para buscar contexto aos poucos e `context-budget` para decidir quanto dele cabe na conversa.

Abra o ID para ler o manifesto na versão indicada do GitHub. `M` exige invocação manual. Com `?`, confira o modo na fonte. Respeite o pedido e as permissões do agente antes de executar qualquer ação.

**Roteiros comuns**

Para comparar opções, procure a família em [passos e validação](../../catalogo/familias.json).

`conselho-decisao` · `desktop-nativo` · `entrevista-plano` · `memoria-aprendizagem` · `plano-persistente` · `refino-prompt` · `transferencia-contexto`

## Tarefas específicas

- [`iterative-retrieval`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/iterative-retrieval/SKILL.md) `M` — Recuperar contexto em etapas para RAG.
- [`continuous-learning`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/continuous-learning/SKILL.md) `M` — Extrator legado descontinuado, consultar continuous-learning-v2.

## Gerenciar contexto e decisões

- [`context-engineering`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/context-engineering/SKILL.md) `M` — Escolher o material relevante no início de uma sessão.
- [`ck`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ck/SKILL.md) `M` — Retomar a memória de um projeto no Claude Code com Context Keeper.
- [`context-and-decisions`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/context-and-decisions/SKILL.md) `M` — Registrar o contexto estável do domínio e as decisões duradouras.
- [`recursive-decision-ledger`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/recursive-decision-ledger/SKILL.md) `M` — Preservar um histórico de decisões ao longo de várias tentativas.

[`context-budget`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/context-budget/SKILL.md) `M` · [`strategic-compact`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/strategic-compact/SKILL.md) `M` · [`unified-memory`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/unified-memory/SKILL.md) `M` · [`rules-distill`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/rules-distill/SKILL.md) `M`

## Planejar tarefas em arquivos

- [`planning-with-files`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/.codex/skills/planning-with-files/SKILL.md) `?` — Plano padrão com etapas, descobertas e histórico local.
- [`planning-with-files-ar`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/skills/i18n/planning-with-files-ar/SKILL.md) `M` — Operador e artefatos de planejamento em árabe.
- [`planning-with-files-de`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/skills/i18n/planning-with-files-de/SKILL.md) `M` — Documentação de progresso em alemão.
- [`planning-with-files-es`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/skills/i18n/planning-with-files-es/SKILL.md) `M` — Planejamento e acompanhamento em espanhol.
- [`planning-with-files-zh`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/skills/i18n/planning-with-files-zh/SKILL.md) `M` — Plano em chinês simplificado.
- [`planning-with-files-zht`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/skills/i18n/planning-with-files-zht/SKILL.md) `M` — Plano em chinês tradicional.
- [`secure-planning-with-files`](https://github.com/OthmanAdi/planning-with-files/blob/3cc19dff50082b3e3bb79b92a48393ce1fcb91ce/secure-planning/skill/SKILL.md) `M` — Linux com isolamento por identificador e sem reaproveitar históricos de sessões. Verifique o ambiente específico.

## Trabalhar com especificações e planos

- [`interview-me`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/interview-me/SKILL.md) `M` — O resultado desejado ainda precisa ser definido.

[`blueprint`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/blueprint/SKILL.md) `M` · [`planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/planning-and-task-breakdown/SKILL.md) `M` · [`plan-canvas`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/plan-canvas/SKILL.md) `M` · [`plan-orchestrate`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/plan-orchestrate/SKILL.md) `M` · [`constraint-driven-development`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/constraint-driven-development/SKILL.md) `M` · [`intent-driven-development`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/intent-driven-development/SKILL.md) `M` · [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/spec-driven-development/SKILL.md) `M` · [`source-driven-development`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/source-driven-development/SKILL.md) `M` · [`idea-refine`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/idea-refine/SKILL.md) `M`

## Desenhar agentes e ambientes de execução

[`agent-harness-construction`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-harness-construction/SKILL.md) `M` · [`agentic-engineering`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agentic-engineering/SKILL.md) `M` · [`agentic-os`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agentic-os/SKILL.md) `M` · [`ai-first-engineering`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ai-first-engineering/SKILL.md) `M` · [`autonomous-agent-harness`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/autonomous-agent-harness/SKILL.md) `M` · [`deepseek-harness-setup`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/deepseek-harness-setup/SKILL.md) `M` · [`enterprise-agent-ops`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/enterprise-agent-ops/SKILL.md) `M` · [`gan-style-harness`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/gan-style-harness/SKILL.md) `M` · [`nanoclaw-repl`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nanoclaw-repl/SKILL.md) `M` · [`nasiko-control-plane`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nasiko-control-plane/SKILL.md) `M` · [`openclaw-persona-forge`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/openclaw-persona-forge/SKILL.md) `M`

## Coordenar equipes e delegar tarefas

- [`agent-sort`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-sort/SKILL.md) `M` — Separar as ferramentas ECC de uso diário das que serão consultadas sob demanda.
- [`council`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/council/SKILL.md) `M` — Discussão estruturada de uma decisão com posições divergentes. Exige chamada explícita.
- [`ecc-council`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/pi/core/skills/ecc-council/SKILL.md) `?` — A mesma dinâmica na distribuição ECC para outro cliente. Confira a política do cliente antes de ativar.

[`dev-team`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/dev-team/SKILL.md) `M` · [`devfleet`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/devfleet/SKILL.md) `M` · [`team-agent-orchestration`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/team-agent-orchestration/SKILL.md) `M` · [`team-builder`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/team-builder/SKILL.md) `M` · [`parallel-execution-optimizer`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/parallel-execution-optimizer/SKILL.md) `M` · [`dmux-workflows`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/dmux-workflows/SKILL.md) `M` · [`council-multi-model`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/council-multi-model/SKILL.md) `M`

## Repetir, aprovar e melhorar tarefas

- [`continuous-learning-v2`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/continuous-learning-v2/SKILL.md) `M` — Fluxo atual para transformar padrões recorrentes em sugestões revisáveis.

[`autonomous-loops`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/autonomous-loops/SKILL.md) `M` · [`continuous-agent-loop`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/continuous-agent-loop/SKILL.md) `M` · [`dynamic-workflow-mode`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/dynamic-workflow-mode/SKILL.md) `M` · [`operator-approval-loop`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/operator-approval-loop/SKILL.md) `M` · [`loop-me`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/in-progress/loop-me/SKILL.md) `M`

## Orquestrar implementação e correções

- [`orch-add-feature`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-add-feature/SKILL.md) `M` — Introduzir uma funcionalidade nova.
- [`orch-change-feature`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-change-feature/SKILL.md) `M` — Mudar o comportamento esperado de uma funcionalidade existente.
- [`orch-fix-defect`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-fix-defect/SKILL.md) `M` — Corrigir um desvio em relação ao comportamento esperado.

[`orch-build-mvp`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-build-mvp/SKILL.md) `M` · [`orch-pipeline`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-pipeline/SKILL.md) `M` · [`orch-refine-code`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/orch-refine-code/SKILL.md) `M` · [`ralphinho-rfc-pipeline`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ralphinho-rfc-pipeline/SKILL.md) `M` · [`platform-factory`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/platform-factory/SKILL.md) `M`

## Avaliar agentes e detectar regressões

[`santa-method`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/santa-method/SKILL.md) `M` · [`agent-architecture-audit`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-architecture-audit/SKILL.md) `M` · [`agent-eval`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-eval/SKILL.md) `M` · [`agent-introspection-debugging`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-introspection-debugging/SKILL.md) `M` · [`agent-runtime-gateway-smoke-test`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-runtime-gateway-smoke-test/SKILL.md) `M` · [`agent-self-evaluation`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-self-evaluation/SKILL.md) `M` · [`ai-regression-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ai-regression-testing/SKILL.md) `M` · [`eval-harness`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/eval-harness/SKILL.md) `M` · [`loop-design-check`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/loop-design-check/SKILL.md) `M` · [`automation-audit-ops`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/automation-audit-ops/SKILL.md) `M`

## Otimizar prompts e custo de modelos

- [`prompt-master`](https://github.com/nidhinjs/prompt-master/blob/b9f82f6173b93bc6a2663c131262aa49150ca045/SKILL.md) `?` — Pedido explícito de criação ou adaptação para uma ferramenta de destino.
- [`prompt-optimizer`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/prompt-optimizer/SKILL.md) `M` — Diagnóstico de um rascunho e mapeamento para recursos ECC disponíveis.

[`prompt-caching-strategy`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/prompt-caching-strategy/SKILL.md) `M` · [`cost-aware-llm-pipeline`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/cost-aware-llm-pipeline/SKILL.md) `M` · [`cost-tracking`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/cost-tracking/SKILL.md) `M` · [`ecc-tools-cost-audit`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ecc-tools-cost-audit/SKILL.md) `M` · [`token-budget-advisor`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/token-budget-advisor/SKILL.md) `M` · [`token-card`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/token-card/SKILL.md) `M`

## Auditar catálogo e compatibilidade de skills

[`skill-comply`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/skill-comply/SKILL.md) `M` · [`skill-host-compat`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/skill-host-compat/SKILL.md) `M` · [`skill-scout`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/skill-scout/SKILL.md) `M` · [`skill-stocktake`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/skill-stocktake/SKILL.md) `M` · [`using-agent-skills`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md) `M` · [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/setup-matt-pocock-skills/SKILL.md) `M`

## Configurar ferramentas e convenções ECC

[`configure-ecc`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/configure-ecc/SKILL.md) `M` · [`config-gc`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/config-gc/SKILL.md) `M` · [`config-health`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/config-health/SKILL.md) `M` · [`ecc-conventions`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/.agents/skills/ecc-conventions/SKILL.md) `M` · [`ecc-guide`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ecc-guide/SKILL.md) `M` · [`ecc-recipes`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ecc-recipes/SKILL.md) `M` · [`hermes-imports`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/hermes-imports/SKILL.md) `M` · [`hookify-rules`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/hookify-rules/SKILL.md) `M`

## Construir servidores MCP e conectores

[`mcp-server-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/mcp-server-patterns/SKILL.md) `M` · [`api-connector-builder`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/api-connector-builder/SKILL.md) `M`

## Controlar aplicativos e terminal

- [`agent-desktop`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop/SKILL.md) `M` — Ação na interface com o ambiente de acessibilidade pronto.
- [`agent-desktop-linux`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop-linux/SKILL.md) `M` — Verificação do barramento de acessibilidade e da sessão gráfica no Linux.
- [`agent-desktop-macos`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop-macos/SKILL.md) `M` — Permissões e identidade de controles nativos no macOS.
- [`agent-desktop-windows`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop-windows/SKILL.md) `M` — Preparação e diagnóstico no Windows, inclusive sessão interativa e foco.

[`agent-desktop-ffi`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop-ffi/SKILL.md) `M` · [`terminal-opener`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/terminal-opener/SKILL.md) `M` · [`terminal-ops`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/terminal-ops/SKILL.md) `M`

## Transferir contexto entre agentes

- [`claude-handoff`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/in-progress/claude-handoff/SKILL.md) `M` — Retomar imediatamente com um agente em segundo plano em ambiente Claude compatível e mediante autorização.
- [`handoff`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/handoff/SKILL.md) `M` — Entregar a uma pessoa ou agente um resumo reutilizável.

[`writing-for-agents`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/writing-for-agents/SKILL.md) `M`

## Busca local opcional

Na raiz do repositório, experimente a consulta abaixo.

```sh
python -I ferramentas/buscar.py "recuperar contexto em etapas para RAG" --categoria agentes
```
