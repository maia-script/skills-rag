# Código e arquitetura

[Guia do agente](../SKILL.md) · [Famílias](../../docs/fusoes.md) · 98 skills · 16 tarefas

Use `laravel-plugin-discovery` para avaliar um pacote e `laravel-patterns` para estruturar a aplicação. Para testes, veja [Qualidade](qualidade.md).

Abra o ID para ler o manifesto na versão indicada do GitHub. `M` exige invocação manual. Com `?`, confira o modo na fonte. Respeite o pedido e as permissões do agente antes de executar qualquer ação.

**Roteiros comuns**

Para comparar opções, procure a família em [passos e validação](../../catalogo/familias.json).

`aprendizado-codigo` · `entrevista-plano` · `integracao-projeto`

## Tarefas específicas

- [`understand`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand/SKILL.md) `?` — Mapear repositório e gerar grafo de código.
- [`understand-publish`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-publish/SKILL.md) `M` — Publicar grafo na nuvem mediante autorização.
- [`prototype`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/prototype/SKILL.md) `M` — Validar hipótese de lógica com protótipo descartável.
- [`laravel-plugin-discovery`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/laravel-plugin-discovery/SKILL.md) `M` — Encontrar pacote PHP compatível e avaliar manutenção no Laravel.
- [`laravel-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/laravel-patterns/SKILL.md) `M` — Arquitetura de aplicações Laravel PHP.
- [`godot-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/godot-patterns/SKILL.md) `M` — Desenvolver jogos Godot.

## Explicar arquitetura e navegar no projeto

- [`understand-chat`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-chat/SKILL.md) `?` — Pergunta pontual sobre o projeto e suas relações.
- [`understand-dashboard`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-dashboard/SKILL.md) `?` — Explorar visualmente o grafo do projeto.
- [`understand-domain`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-domain/SKILL.md) `?` — Navegar pelos conceitos de negócio do projeto.
- [`understand-explain`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-explain/SKILL.md) `?` — Análise detalhada de um arquivo, símbolo ou fluxo.
- [`understand-onboard`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-onboard/SKILL.md) `?` — Produzir o guia a partir de um grafo existente e compatível com a revisão atual.
- [`code-tour`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/code-tour/SKILL.md) `M` — Entregar um roteiro navegável no formato CodeTour com âncoras em arquivos.
- [`codebase-onboarding`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/codebase-onboarding/SKILL.md) `M` — Gerar um guia de entrada a partir da estrutura real do projeto.

[`understand-figma`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-figma/SKILL.md) `?` · [`understand-knowledge`](https://github.com/KnowifyLab/Understand-Anything/blob/a8e7295a024648a918c4b6da1e3baed26c7d1a77/understand-anything-plugin/skills/understand-knowledge/SKILL.md) `?` · [`repo-scan`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/repo-scan/SKILL.md) `M` · [`wayfinder`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/wayfinder/SKILL.md) `M`

## Modelar arquitetura e interfaces de software

- [`architecture-decision-records`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/architecture-decision-records/SKILL.md) `M` — Documentar alternativas, escolha e consequências de arquitetura.
- [`contract-first`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/contract-first/SKILL.md) `M` — Acordar um contrato verificável entre os serviços antes da implementação.

[`api-and-interface-design`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/api-and-interface-design/SKILL.md) `M` · [`api-design`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/api-design/SKILL.md) `M` · [`architecture-diagram`](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/.agents/skills/architecture-diagram/SKILL.md) `?` · [`backend-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/backend-patterns/SKILL.md) `M` · [`codebase-design`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/codebase-design/SKILL.md) `M` · [`domain-modeling`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/domain-modeling/SKILL.md) `M` · [`hexagonal-architecture`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/hexagonal-architecture/SKILL.md) `M` · [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/improve-codebase-architecture/SKILL.md) `M` · [`setup-ts-deep-modules`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/in-progress/setup-ts-deep-modules/SKILL.md) `M` · [`module-governance`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/module-governance/SKILL.md) `M`

## Especificar tarefas e implementar funcionalidades

- [`grill-me`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grill-me/SKILL.md) `M` — Existe um plano inicial com premissas a desafiar.
- [`grill-with-docs`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/grill-with-docs/SKILL.md) `M` — A discussão também deve gerar glossário e registro das decisões.
- [`grilling`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling/SKILL.md) `M` — O autor quer submeter uma ideia ou decisão a questionamento direto.

[`ask-matt`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/ask-matt/SKILL.md) `M` · [`implement`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/implement/SKILL.md) `M` · [`implement-spec`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/implement-spec/SKILL.md) `M` · [`incremental-implementation`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md) `M` · [`software-factory`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/in-progress/software-factory/SKILL.md) `M` · [`to-questionnaire`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/to-questionnaire/SKILL.md) `M` · [`to-spec`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md) `M` · [`to-tickets`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-tickets/SKILL.md) `M` · [`wizard`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/wizard/SKILL.md) `M`

## Simplificar e modernizar código legado

[`brownfield-retrospective`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/brownfield-retrospective/SKILL.md) `M` · [`code-simplification`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md) `M` · [`coding-standards`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/coding-standards/SKILL.md) `M` · [`deprecation-and-migration`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/deprecation-and-migration/SKILL.md) `M` · [`inherit-legacy-style`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/inherit-legacy-style/SKILL.md) `M`

## Backend Python e tarefas assíncronas

- [`django-celery`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/django-celery/SKILL.md) `M` — Executar trabalho assíncrono fora do ciclo de uma requisição.

[`python-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/python-patterns/SKILL.md) `M` · [`fastapi-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/fastapi-patterns/SKILL.md) `M` · [`django-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/django-patterns/SKILL.md) `M`

## Desenvolver com JVM e persistência

[`java-coding-standards`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/java-coding-standards/SKILL.md) `M` · [`jpa-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/jpa-patterns/SKILL.md) `M` · [`mybatis-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/mybatis-patterns/SKILL.md) `M` · [`quarkus-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/quarkus-patterns/SKILL.md) `M` · [`springboot-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/springboot-patterns/SKILL.md) `M` · [`kotlin-coroutines-flows`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kotlin-coroutines-flows/SKILL.md) `M` · [`kotlin-exposed-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kotlin-exposed-patterns/SKILL.md) `M` · [`kotlin-ktor-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kotlin-ktor-patterns/SKILL.md) `M` · [`kotlin-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kotlin-patterns/SKILL.md) `M`

## Programação de sistemas e linguagens

[`cpp-coding-standards`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/cpp-coding-standards/SKILL.md) `M` · [`dotnet-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/dotnet-patterns/SKILL.md) `M` · [`golang-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/golang-patterns/SKILL.md) `M` · [`perl-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/perl-patterns/SKILL.md) `M` · [`rails-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/rails-patterns/SKILL.md) `M` · [`rust-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/rust-patterns/SKILL.md) `M` · [`tinystruct-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/tinystruct-patterns/SKILL.md) `M`

## Desenvolver para navegador com JavaScript e TypeScript

- [`react-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/react-patterns/SKILL.md) `M` — Estruturar componentes e estado em React.
- [`react-performance`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/react-performance/SKILL.md) `M` — Investigar o custo de renderização em React.

[`angular-developer`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/angular-developer/SKILL.md) `M` · [`bun-runtime`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/bun-runtime/SKILL.md) `M` · [`frontend-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/frontend-patterns/SKILL.md) `M` · [`frontend-ui-engineering`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/frontend-ui-engineering/SKILL.md) `M` · [`nestjs-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nestjs-patterns/SKILL.md) `M` · [`nextjs-turbopack`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nextjs-turbopack/SKILL.md) `M` · [`nodejs-keccak256`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nodejs-keccak256/SKILL.md) `M` · [`nuxt4-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/nuxt4-patterns/SKILL.md) `M` · [`typescript-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/typescript-patterns/SKILL.md) `M` · [`ui-to-vue`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/ui-to-vue/SKILL.md) `M` · [`vite-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/vite-patterns/SKILL.md) `M` · [`vue-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/vue-patterns/SKILL.md) `M`

## Aplicativos móveis e multiplataforma

[`android-clean-architecture`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/android-clean-architecture/SKILL.md) `M` · [`compose-multiplatform-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/compose-multiplatform-patterns/SKILL.md) `M` · [`dart-flutter-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/dart-flutter-patterns/SKILL.md) `M` · [`mobile-native`](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/mobile-native/SKILL.md) `M` · [`react-native-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/react-native-patterns/SKILL.md) `M` · [`swift-actor-persistence`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/swift-actor-persistence/SKILL.md) `M` · [`swift-concurrency-6-2`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/swift-concurrency-6-2/SKILL.md) `M` · [`swift-protocol-di-testing`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/swift-protocol-di-testing/SKILL.md) `M` · [`swiftui-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/swiftui-patterns/SKILL.md) `M` · [`write-swift`](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/write-swift/SKILL.md) `M`

## Analisar software e ferramentas locais

[`leanrea`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/leanrea/SKILL.md) `M` · [`reverse-engineer-anything`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/reverse-engineer-anything/SKILL.md) `M` · [`rea-analysis-optimization`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-analysis-optimization/SKILL.md) `M` · [`rea-artifact-format`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-artifact-format/SKILL.md) `M` · [`rea-bug-fix`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-bug-fix/SKILL.md) `M` · [`rea-changelog-update`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-changelog-update/SKILL.md) `M` · [`rea-ci-tests-audit`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-ci-tests-audit/SKILL.md) `M` · [`rea-tool-design`](https://github.com/morluto/rea/blob/e04221dd605fd89aba18deaf41762bc7233d1fd6/.agents/skills/rea-tool-design/SKILL.md) `M`

## Busca local opcional

Na raiz do repositório, experimente a consulta abaixo.

```sh
python -I ferramentas/buscar.py "encontrar plugin para Laravel" --categoria codigo
```
