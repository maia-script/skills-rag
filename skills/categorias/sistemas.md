# Infraestrutura e redes

[Guia do agente](../SKILL.md) · [Famílias](../../docs/fusoes.md) · 26 skills · 4 tarefas

Use `homelab-network-readiness` para avaliar pré-requisitos e `network-config-validation` para conferir uma configuração antes da implantação.

Abra o ID para ler o manifesto na versão indicada do GitHub. `M` exige invocação manual. Com `?`, confira o modo na fonte. Respeite o pedido e as permissões do agente antes de executar qualquer ação.

**Roteiros comuns**

Para comparar opções, procure a família em [passos e validação](../../catalogo/familias.json).

`controle-versoes`

## Gerenciar repositórios Git e GitHub

- [`git-workflow`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/git-workflow/SKILL.md) `M` — Escolher estratégia de branches, histórico e integração.
- [`git-workflow-and-versioning`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/git-workflow-and-versioning/SKILL.md) `M` — Separar alterações locais, resolver conflitos e organizar commits.

[`git-guardrails-claude-code`](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/misc/git-guardrails-claude-code/SKILL.md) `M` · [`github-ops`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/github-ops/SKILL.md) `M` · [`opensource-pipeline`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/opensource-pipeline/SKILL.md) `M`

## Operar integração contínua e implantação

- [`canary-watch`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/canary-watch/SKILL.md) `M` — Verificar URLs e recursos depois de publicar uma versão.

[`ci-cd-and-automation`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/ci-cd-and-automation/SKILL.md) `M` · [`deployment-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/deployment-patterns/SKILL.md) `M` · [`docker-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/docker-patterns/SKILL.md) `M` · [`flox-environments`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/flox-environments/SKILL.md) `M` · [`generating-python-installer`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/generating-python-installer/SKILL.md) `M` · [`kubernetes-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/kubernetes-patterns/SKILL.md) `M` · [`observability-and-instrumentation`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/observability-and-instrumentation/SKILL.md) `M` · [`shipping-and-launch`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/shipping-and-launch/SKILL.md) `M` · [`terraform-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/terraform-patterns/SKILL.md) `M` · [`uncloud`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/uncloud/SKILL.md) `M`

## Infraestrutura e redes domésticas

[`homelab-network-readiness`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/homelab-network-readiness/SKILL.md) `M` · [`homelab-network-setup`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/homelab-network-setup/SKILL.md) `M` · [`homelab-pihole-dns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/homelab-pihole-dns/SKILL.md) `M` · [`homelab-vlan-segmentation`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/homelab-vlan-segmentation/SKILL.md) `M` · [`homelab-wireguard-vpn`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/homelab-wireguard-vpn/SKILL.md) `M`

## Administrar e diagnosticar redes

- [`network-interface-health`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/network-interface-health/SKILL.md) `M` — Investigar a saúde de interfaces e enlaces.

[`cisco-ios-patterns`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/cisco-ios-patterns/SKILL.md) `M` · [`netmiko-ssh-automation`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/netmiko-ssh-automation/SKILL.md) `M` · [`network-bgp-diagnostics`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/network-bgp-diagnostics/SKILL.md) `M` · [`network-config-validation`](https://github.com/affaan-m/ECC/blob/794513ac4b188d2bca645a9e44e258c89c8ba92e/skills/network-config-validation/SKILL.md) `M`

## Busca local opcional

Na raiz do repositório, experimente a consulta abaixo.

```sh
python -I ferramentas/buscar.py "validar configuração de roteador" --categoria sistemas
```
