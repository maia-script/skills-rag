# Revisão entre agentes

Codex e Gemini podem trabalhar com a mesma referência Git sem compartilhar sessão, credenciais ou histórico. O agente que implementa informa o hash de um commit. O segundo revisa a mesma revisão em uma cópia separada. Quem implementou reproduz a falha antes de corrigir.

## Pedido de revisão pronto para copiar

> Leia o AGENTS.md e o skills/SKILL.md de maia-script/skills-rag na revisão que informei. Trabalhe somente em leitura. Escolha dez pedidos novos, um por categoria. Registre o ID esperado com base no manifesto antes de rodar a busca. Compare o primeiro resultado e os três primeiros. Examine também uma ambiguidade, um caso sem fonte e uma fusão de skills. Para cada falha, traga o pedido mínimo, o resultado esperado, o observado, o caminho e a linha. Não envie arquivos privados.

## Modelo de passagem

```md
### Revisão
- Repositório e commit
- Objetivo e limites
- Ambiente e comandos
- IDs e fontes consultados

| Pedido | Esperado | Observado | Evidência | Impacto |
| --- | --- | --- | --- | --- |

### Próxima ação
- Correção sugerida
- Teste que deveria passar
- Pendências de acesso
```

Use um arquivo local ou uma revisão de código autorizada. Em uma revisão sem terminal, cite os links e marque as verificações que dependem de execução. Nunca atribua a outro agente uma revisão que ele ainda não fez.

A biblioteca `MAIA-AI` é um projeto separado. Uma auditoria dela precisa do commit e do catálogo dela. Ao comparar com `skills-rag`, cruze o ID, a origem e o hash antes de concluir que duas entradas são equivalentes.
