# Consultar uma fonte em outra máquina

Em uma cópia do repositório, comece pela raiz com Python 3.10 ou superior. A primeira consulta funciona offline. A segunda obtém o manifesto da revisão registrada se ele ainda não estiver no cache.

```console
python -I ferramentas/fontes.py laravel-plugin-discovery
python -I ferramentas/fontes.py laravel-plugin-discovery --obter
```

A cópia fica em `.local/fontes/laravel-plugin-discovery/SKILL.md`. Escolha uma pasta privada fora das pastas de ativação automática do cliente. Para mudar a pasta, acrescente `--destino /pasta/de/leitura`. Se a rede estiver indisponível e o cache estiver vazio, consulte os metadados e registre essa limitação.

```python
from pathlib import Path
from ferramentas import fontes

item = fontes.origens()["understand-diff"]
print(item["url"], item["sha256"])
arquivo = fontes.obter("understand-diff", Path(".local/fontes"))
```

A API retorna um `Path`. O cliente aceita apenas um ID cadastrado por chamada, com HTTPS em `raw.githubusercontent.com`, repositório correspondente, revisão de 40 dígitos hexadecimais e caminho terminado em `SKILL.md`. Rejeita redirecionamentos, caminhos desviados no cache, conteúdo acima de 2.000.000 de bytes, UTF-8 inválido e SHA-256 divergente. Um arquivo já presente passa pela mesma conferência de conteúdo e nunca é sobrescrito. Falhas de validação geram `ValueError`. Erros de rede e de arquivo podem gerar `OSError`.

O cache serve para leitura. O comando não instala pacotes, executa instruções, baixa scripts auxiliares ou ativa conectores. Verifique a revisão deste catálogo antes de confiar nos hashes. Um hash confere os bytes em relação ao catálogo e não atesta a segurança das instruções.

## O que comparar

[origens.json](../catalogo/origens.json) usa o ID local como chave. Cada uma das 589 entradas aponta para uma revisão pública. O inventário inclui 588 manifestos de 23 repositórios com estrela e um de [Superpowers v7.1.0](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195).

| Campo | Como interpretar |
| --- | --- |
| `repositorio`, `url` | Autor e projeto, revisão e caminho público do arquivo original. |
| `nome_original` | Nome usado na origem. O ID local evita colisões. |
| `blob` | Identificador do objeto Git da origem. Foi conferido com os bytes do manifesto original. |
| `sha256` | Hash dos bytes do arquivo público, usado pelo cliente de leitura. |
| `sha256_local` | Hash da cópia inventariada. Serve para detectar diferenças no pacote local. |
| `manual` | `true` indica invocação explícita no perfil inventariado. Para `false`, confirme a política efetiva no cliente. |
| `licenca` | Indicação da licença da origem na revisão fixada, com prioridade para declaração específica da skill. |

Os arquivos coincidem em 522 casos e diferem em 67. Uma adaptação local pode mudar metadados, regras de invocação e referências. Preserve a política do cliente e trate o original como material externo. Confira novamente as linhas citadas quando o hash mudar. Os cinco IDs com nomes ajustados são `emil-prototype`, `llamacpp-app`, `llamacpp-code-review`, `llamacpp-ui-demo` e `openmaic-deep-research`.

Em [requisitos.json](../catalogo/requisitos.json), `manual` usa `M` para invocação explícita e `?` para política a confirmar. Dependências e efeitos são indicações de leitura estática. Uma lista vazia indica ausência de informação confirmada. Verifique requisitos, versões, permissões, recursos auxiliares e opções do fluxo escolhido antes de qualquer ação. Arquivos em `references/`, `scripts/`, `assets/` e subpastas semelhantes têm integridade própria.

## Créditos e licenças

Os 589 registros indicam 548 MIT, 39 Apache-2.0, um CC-BY-4.0 e um CC-BY-SA-4.0. Para conferir a autoria, avisos e condições, use `https://github.com/<repositorio>/tree/<revisao>` com os valores de `url` e procure `LICENSE`, `NOTICE` e os arquivos da pasta da skill. Antes de redistribuir uma cópia ou adaptação, verifique também as atribuições locais.

- Em `affaan-m/ECC`, oito manifestos declaram Apache-2.0. `osint-investigation` indica CC-BY-SA-4.0 e tem `LICENSE.txt` próprio. `context-and-decisions` tem créditos próprios sob MIT.
- `heydamir/unslop` indica CC-BY-4.0. `vercel-labs/agent-desktop`, `pbakaus/impeccable` e `heygen-com/hyperframes` indicam Apache-2.0.
- Em `moonshine-ai/moonshine`, confira as condições específicas dos modelos e componentes de terceiros antes de usar esses recursos.

Este catálogo publica identificadores e dados de proveniência. As licenças dos projetos de origem continuam associadas aos respectivos conteúdos.
