# Qualidade e testes

[Guia do agente](../SKILL.md) · [Famílias](../../docs/fusoes.md) · 72 skills · 14 tarefas

Use `change-impact` antes da edição e `understand-diff` para avaliar as alterações já feitas. Para comparar concorrentes, procure `benchmark-methodology`.

Abra o ID para ler o manifesto na versão indicada do GitHub. `M` exige invocação manual. Com `?`, confira o modo na fonte. Respeite o pedido e as permissões do agente antes de executar qualquer ação.

**Roteiros comuns**

Para comparar opções, procure a família em [passos e validação](../../catalogo/familias.json).

`auditoria-navegador` · `checagem-entrega` · `desenvolvimento-testado` · `investigacao-erros` · `medicao-desempenho` · `revisao-codigo`

## Tarefas específicas

- [`understand-diff`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-diff/SKILL.md) `?` — Analisar impacto de mudanças em PR e riscos de pull request.
- [`change-impact`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/change-impact/SKILL.md) `M` — Avaliar efeito de uma alteração antes de editar.
- [`codehealth-mcp`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/codehealth-mcp/SKILL.md) `M` — Revisar saúde estrutural do código com CodeScene.
- [`laravel-tdd`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/laravel-tdd/SKILL.md) `M` — Testes automatizados Pest e PHPUnit no Laravel.
- [`migrate-to-shoehorn`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/misc/migrate-to-shoehorn/SKILL.md) `M` — Migrar asserções de testes TypeScript.
- [`verification-before-completion`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) `?` — Confirmar resultado com evidências antes da entrega.

## Revisar código, commits e contribuições

- [`code-review`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/code-review/SKILL.md) `M` — Comparar mudanças desde uma referência de Git com convenções e especificação do projeto.
- [`code-review-and-quality`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-review-and-quality/SKILL.md) `M` — Revisão geral antes de integrar alterações.
- [`flutter-dart-code-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/flutter-dart-code-review/SKILL.md) `M` — Revisão de código móvel específico de Flutter e Dart.
- [`llamacpp-code-review`](https://github.com/ggml-org/llama.cpp/blob/055a5ff6dc75d2d1bd8b98ea808ee3dac367a904/skills/code-review/SKILL.md) `M` — Revisão de mudanças no projeto llama.cpp e suas convenções.

[`conventional-commit-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/conventional-commit-review/SKILL.md) `M` · [`ecc-contribution-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ecc-contribution-review/SKILL.md) `M` · [`issue-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/issue-review/SKILL.md) `M` · [`plankton-code-quality`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/plankton-code-quality/SKILL.md) `M` · [`pr`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/pr/SKILL.md) `M` · [`triage`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/triage/SKILL.md) `M`

## Depurar erros e validar hipóteses

- [`debugging-and-error-recovery`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/debugging-and-error-recovery/SKILL.md) `M` — Falha de teste, compilação ou comportamento inesperado com origem incerta.
- [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/diagnosing-bugs/SKILL.md) `M` — Defeito intermitente, causa difícil de isolar ou regressão de desempenho.

[`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/doubt-driven-development/SKILL.md) `M` · [`error-handling`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/error-handling/SKILL.md) `M`

## Escrever testes antes do código

- [`tdd`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/tdd/SKILL.md) `M` — Cortar a funcionalidade em fatias observáveis pela interface pública.
- [`tdd-workflow`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/tdd-workflow/SKILL.md) `M` — Cobertura combinada de testes unitários, integração e ponta a ponta no fluxo ECC.
- [`test-driven-development`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md) `M` — Ciclo incremental de teste, implementação e refatoração.
- [`django-tdd`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/django-tdd/SKILL.md) `M` — Aplicação Django ou API REST com pytest-django.
- [`quarkus-tdd`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/quarkus-tdd/SKILL.md) `M` — Projeto Quarkus com testes REST ou mensageria.
- [`springboot-tdd`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/springboot-tdd/SKILL.md) `M` — Projeto Spring Boot com JUnit e testes da camada web.

[`test-collaboration`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/test-collaboration/SKILL.md) `M`

## Testar componentes por linguagem

[`cpp-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/cpp-testing/SKILL.md) `M` · [`csharp-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/csharp-testing/SKILL.md) `M` · [`fsharp-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/fsharp-testing/SKILL.md) `M` · [`godot-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/godot-testing/SKILL.md) `M` · [`golang-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/golang-testing/SKILL.md) `M` · [`kotlin-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kotlin-testing/SKILL.md) `M` · [`perl-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/perl-testing/SKILL.md) `M` · [`python-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/python-testing/SKILL.md) `M` · [`react-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/react-testing/SKILL.md) `M` · [`rust-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/rust-testing/SKILL.md) `M` · [`yoruba-localization-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/yoruba-localization-testing/SKILL.md) `M`

## Testes ponta a ponta e navegação

- [`browser-qa`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/browser-qa/SKILL.md) `M` — Conferência de uma versão implantada com automação de navegador disponível.
- [`browser-testing-with-devtools`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/browser-testing-with-devtools/SKILL.md) `M` — Inspeção de DOM, console e rede com Chrome DevTools MCP.
- [`click-path-audit`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/click-path-audit/SKILL.md) `M` — Conferir os caminhos que uma pessoa pode percorrer pela interface.
- [`windows-desktop-e2e`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/windows-desktop-e2e/SKILL.md) `M` — Verificar o fluxo em um aplicativo desktop no Windows.

[`e2e-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/e2e-testing/SKILL.md) `M`

## Validar versão, qualidade e regressões

- [`verification-loop`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/verification-loop/SKILL.md) `M` — Executar as verificações previstas pelo próprio repositório.
- [`django-verification`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/django-verification/SKILL.md) `M` — Projeto Django com verificação de migrações e testes Python.
- [`laravel-verification`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/laravel-verification/SKILL.md) `M` — Projeto Laravel com validação de ambiente, análise PHP e testes.
- [`quarkus-verification`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/quarkus-verification/SKILL.md) `M` — Aplicação Quarkus com verificações específicas da pilha.
- [`springboot-verification`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/springboot-verification/SKILL.md) `M` — Aplicação Spring Boot com processo Maven ou Gradle.

[`delivery-gate`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/delivery-gate/SKILL.md) `M` · [`module-regression`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/module-regression/SKILL.md) `M` · [`production-audit`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/production-audit/SKILL.md) `M`

## Auditar integrações, segredos e controles defensivos

[`agent-security-hardening`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/agent-security-hardening/SKILL.md) `M` · [`defi-amm-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/defi-amm-security/SKILL.md) `M` · [`django-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/django-security/SKILL.md) `M` · [`gateguard`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/gateguard/SKILL.md) `M` · [`laravel-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/laravel-security/SKILL.md) `M` · [`llm-trading-agent-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/llm-trading-agent-security/SKILL.md) `M` · [`mcp-dependency-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/mcp-dependency-review/SKILL.md) `M` · [`perl-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/perl-security/SKILL.md) `M` · [`quarkus-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/quarkus-security/SKILL.md) `M` · [`rails-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/rails-security/SKILL.md) `M` · [`safety-guard`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/safety-guard/SKILL.md) `M` · [`security-and-hardening`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/security-and-hardening/SKILL.md) `M` · [`security-review`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/security-review/SKILL.md) `M` · [`security-scan`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/security-scan/SKILL.md) `M` · [`springboot-security`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/springboot-security/SKILL.md) `M` · [`workspace-surface-audit`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/workspace-surface-audit/SKILL.md) `M`

## Medir latência e desempenho

- [`benchmark`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/benchmark/SKILL.md) `M` — Estabelecer uma linha de base de latência, execução ou renderização.
- [`benchmark-methodology`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/benchmark-methodology/SKILL.md) `M` — Pontuar concorrentes em uma avaliação comparativa de mercado.
- [`benchmark-optimization-loop`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/benchmark-optimization-loop/SKILL.md) `M` — Comparar variantes com objetivo e restrições definidos.
- [`performance-optimization`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/performance-optimization/SKILL.md) `M` — Encontrar gargalos antes de aplicar uma mudança no código.

[`latency-critical-systems`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/latency-critical-systems/SKILL.md) `M`

## Busca local opcional

Na raiz do repositório, experimente a consulta abaixo.

```sh
python -I ferramentas/buscar.py "escrever testes em Laravel com Pest" --categoria qualidade
```
