"""Gera páginas de consulta por tarefa, sem rede nem dependências externas."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CATALOGO = RAIZ / "catalogo"
DESTINO = RAIZ / "skills" / "categorias"

# Nome da categoria, exemplo de consulta e um contraste frequente entre tarefas.
CATEGORIAS = {
    "agentes": (
        "Agentes e automação", "recuperar contexto em etapas para RAG",
        "Use `iterative-retrieval` para buscar contexto aos poucos e `context-budget` "
        "para decidir quanto dele cabe na conversa.",
    ),
    "codigo": (
        "Código e arquitetura", "encontrar plugin para Laravel",
        "Use `laravel-plugin-discovery` para avaliar um pacote e `laravel-patterns` "
        "para estruturar a aplicação. Para testes, veja [Qualidade](qualidade.md).",
    ),
    "qualidade": (
        "Qualidade e testes", "escrever testes em Laravel com Pest",
        "Use `change-impact` antes da edição e `understand-diff` para avaliar as "
        "alterações já feitas. Para comparar concorrentes, procure `benchmark-methodology`.",
    ),
    "sistemas": (
        "Infraestrutura e redes", "validar configuração de roteador",
        "Use `homelab-network-readiness` para avaliar pré-requisitos e "
        "`network-config-validation` para conferir uma configuração antes da implantação.",
    ),
    "dados": (
        "Dados, modelos e pesquisa", "ler artigo científico do arXiv",
        "Confira no Itô a disponibilidade de treinamento com `ito-training` e de "
        "inferência com `ito-inference`. Antes de programar, busque soluções com `search-first`.",
    ),
    "design": (
        "Design de interfaces", "auditar acessibilidade e contraste",
        "Use `emil-prototype` para comparar variantes visuais. Para testar uma hipótese "
        "de lógica, veja `prototype` em [Código](codigo.md).",
    ),
    "audiovisual": (
        "Vídeo, imagem e áudio", "editar filmagens e ajustar som",
        "Use `video-editing` quando já houver material bruto e `video` para escolher "
        "o formato de uma nova peça de marketing.",
    ),
    "marketing": (
        "Marketing e crescimento", "auditar SEO e tráfego orgânico",
        "Use `analytics` para medir o tráfego, `conversion-tracking` para registrar "
        "eventos e `attribution` para estimar a contribuição de cada canal.",
    ),
    "conhecimento": (
        "Documentação e ensino", "tomar notas em Markdown no Obsidian",
        "Use `obsidian-markdown` para escrever uma nota e `obsidian-cli` para "
        "trabalhar com o cofre pelo terminal.",
    ),
    "operacoes": (
        "Operações e processos", "planejar demanda e estoque",
        "Use `inventory-demand-planning` para dimensionar estoque e "
        "`production-scheduling` para distribuir a produção no tempo.",
    ),
}

# Observações editoriais para distinguir opções em grupos com rótulos abrangentes.
# Os critérios dos membros de famílias vêm diretamente de familias.json.
NOTAS = {
    "ck": "Retomar a memória de um projeto no Claude Code com Context Keeper.",
    "context-and-decisions": "Registrar o contexto estável do domínio e as decisões duradouras.",
    "context-engineering": "Escolher o material relevante no início de uma sessão.",
    "recursive-decision-ledger": "Preservar um histórico de decisões ao longo de várias tentativas.",
    "agent-sort": "Separar as ferramentas ECC de uso diário das que serão consultadas sob demanda.",
    "orch-add-feature": "Introduzir uma funcionalidade nova.",
    "orch-change-feature": "Mudar o comportamento esperado de uma funcionalidade existente.",
    "orch-fix-defect": "Corrigir um desvio em relação ao comportamento esperado.",
    "understand-domain": "Navegar pelos conceitos de negócio do projeto.",
    "understand-dashboard": "Explorar visualmente o grafo do projeto.",
    "contract-first": "Acordar um contrato verificável entre os serviços antes da implementação.",
    "architecture-decision-records": "Documentar alternativas, escolha e consequências de arquitetura.",
    "django-celery": "Executar trabalho assíncrono fora do ciclo de uma requisição.",
    "react-patterns": "Estruturar componentes e estado em React.",
    "react-performance": "Investigar o custo de renderização em React.",
    "benchmark-methodology": "Pontuar concorrentes em uma avaliação comparativa de mercado.",
    "click-path-audit": "Conferir os caminhos que uma pessoa pode percorrer pela interface.",
    "windows-desktop-e2e": "Verificar o fluxo em um aplicativo desktop no Windows.",
    "canary-watch": "Verificar URLs e recursos depois de publicar uma versão.",
    "network-interface-health": "Investigar a saúde de interfaces e enlaces.",
    "metric-reconciliation": "Explicar divergências entre métricas calculadas por fontes diferentes.",
    "ito-baskets": "Consultar cestas de mercados de previsão no Itô.",
    "foundation-models-on-device": "Executar modelos no próprio dispositivo Apple.",
    "llamacpp-app": "Trabalhar nos componentes Svelte do Llama Chat em llama.cpp.",
    "scientific-db-openalex-database": "Encontrar obras, autores e relações de citação.",
    "scientific-db-pubmed-database": "Localizar literatura biomédica.",
    "scientific-db-uspto-database": "Consultar registros de patentes dos Estados Unidos.",
    "design-system": "Extrair tokens e componentes do projeto e conferir consistência.",
    "ui-research": "Comparar referências e soluções disponíveis para uma questão de interface.",
    "fix-layout-shift": "Evitar deslocamentos de conteúdo durante mudanças de estado.",
    "cut-the-curve": "Combinar velocidade e trajetória nas transições entre cenas.",
    "seam-craft": "Conferir se a junção funciona no vídeo renderizado.",
    "changelog-video": "Transformar uma lista de mudanças em um vídeo de atualização.",
    "hyperframes-registry": "Localizar blocos visuais reutilizáveis.",
    "remotion-to-hyperframes": "Migrar uma composição existente do Remotion.",
    "competitor-profiling": "Montar uma ficha datada sobre cada concorrente.",
    "competitors": "Criar páginas que comparam produtos e alternativas.",
    "brand-discovery": "Investigar a identidade da marca por meio de entrevistas.",
    "brand-voice": "Definir o tom e as escolhas de linguagem da marca.",
    "signup": "Reduzir atrito no cadastro.",
    "onboarding": "Orientar os primeiros passos depois do cadastro.",
    "churn-prevention": "Investigar cancelamentos e propor ações de retenção.",
    "build-personal-skill": "Transformar exemplos próprios de aula em uma rotina reutilizável.",
    "classroom-explanation": "Responder a uma dúvida em sala com uma explicação breve.",
    "curriculum-planner": "Organizar objetivos e sequência do currículo.",
    "deep-interactive": "Construir aulas com manipulações e simulações frequentes.",
    "fact-check": "Conferir afirmações do material didático.",
    "feynman-learning": "Localizar lacunas a partir da explicação dada pelo estudante.",
    "future-self-lite": "Ensinar uma função Python que deixa uma mensagem para o futuro.",
    "k12-core-literacy-planning": "Planejar competências na educação básica.",
    "learning-to-learn": "Incluir estratégias de aprendizagem junto ao conteúdo.",
    "lecture-style": "Preparar uma aula expositiva.",
    "long-form-sitting": "Distribuir o tempo de uma sessão longa entre os módulos.",
    "openmaic": "Iniciar o fluxo geral de produção de uma aula.",
    "openmaic-deep-research": "Verificar fontes atuais para fundamentar o conteúdo do curso.",
    "predict-observe-explain": "Pedir uma previsão, observar o resultado e explicar a diferença.",
    "social-emotional-learning": "Desenvolver competências socioemocionais.",
    "spiral-curriculum": "Retomar os mesmos conceitos em níveis crescentes de complexidade.",
    "teacher-style-clone": "Adaptar o estilo de ensino a uma referência autorizada.",
    "understanding-by-design": "Partir dos resultados de aprendizagem e definir evidências.",
    "vocational": "Ensinar uma tarefa profissional com ferramentas e limites de segurança.",
    "workshop-style": "Intercalar demonstrações e exercícios em uma oficina.",
    "zone-of-proximal-development": "Adequar o apoio e o desafio ao nível do estudante.",
    "pbl-project-opening": "Iniciar o projeto e definir o grau de orientação.",
    "pbl-tutor": "Organizar o acompanhamento do estudante ao longo do projeto.",
    "pbl-teach": "Introduzir uma etapa e o que é preciso aprender para tomar decisões.",
    "pbl-explanation": "Explicar um conceito com apoio visual opcional.",
    "pbl-decide": "Ajudar o estudante a pesar alternativas sem escolher por ele.",
    "pbl-plan": "Transformar decisões em um plano revisável.",
    "pbl-code": "Implementar o plano aceito e revisar o resultado.",
    "pbl-check": "Propor um teste que a plataforma consiga avaliar.",
    "pbl-repair": "Retomar o trabalho após uma falha registrada.",
    "pbl-recap": "Revisar a etapa com base nos registros de execução.",
    "customer-billing-ops": "Tratar uma assinatura, cobrança ou reembolso de um cliente.",
    "finance-billing-ops": "Conciliar números de receita, preços e reembolsos.",
    "agent-payment-x402": "Planejar uma integração de pagamentos com limites por tarefa.",
    "roundhouse-x402": "Consultar o catálogo de serviços x402 no Roundhouse.",
}


def link(id_skill, fonte):
    """Aceita somente caminhos de manifesto fixados por commit na origem indicada."""
    url = fonte["url"]
    repo = fonte["repositorio"]
    partes = re.fullmatch(
        r"https://raw\.githubusercontent\.com/([\w-]+/[\w.-]+)/"
        r"([0-9a-f]{40})/((?:[\w.-]+/)*SKILL\.md)", url, re.ASCII,
    )
    if not partes or repo != partes[1] or {"..", "."}.intersection(url.split("/")):
        raise ValueError(f"Origem inválida para {id_skill}")
    return f"https://github.com/{repo}/blob/{partes[2]}/{partes[3]}"


def listar(itens, origens, escolhas):
    """Mantém os critérios específicos junto aos IDs e agrupa os demais links."""
    linhas, diretos = [], []
    for item in itens:
        nome = item["id"]
        fonte = origens[nome]
        modo = item["manual"]
        if modo != ("M" if fonte["manual"] else "?") or item["sha256"] != fonte["sha256_local"]:
            raise ValueError(f"Divergência entre catálogo e origem para {nome}")
        rotulo = f"[`{nome}`]({link(nome, fonte)}) `{modo}`"
        if len(itens) == 1:
            linhas.append(f"- {rotulo} — {item['uso']}.")
        elif nome in escolhas or nome in NOTAS:
            nota = escolhas.get(nome) or NOTAS[nome]
            linhas.append(f"- {rotulo} — {nota}")
        else:
            diretos.append(rotulo)
    if diretos:
        if linhas:
            linhas.append("")
        linhas.append(" · ".join(diretos))
    return linhas


def pagina(categoria, itens, origens, familias):
    titulo, exemplo, dica = CATEGORIAS[categoria]
    por_uso = defaultdict(list)
    for item in itens:
        por_uso[item["uso"]].append(item)

    membros = {item["id"] for item in itens}
    grupos = {k: v for k, v in familias.items() if membros.intersection(v["membros"])}
    escolhas = {k: nota for g in grupos.values() for k, nota in g["escolha"].items()}
    linhas = [
        f"# {titulo}", "",
        f"[Guia do agente](../SKILL.md) · [Famílias](../../docs/fusoes.md) · "
        f"{len(itens)} skills · {len(por_uso)} tarefas", "",
        dica, "",
        "Abra o ID para ler o manifesto na versão indicada do GitHub. "
        "`M` exige invocação manual. Com `?`, confira o modo na fonte. "
        "Respeite o pedido e as permissões do agente antes de executar qualquer ação.", "",
    ]
    if grupos:
        nomes = " · ".join(f"`{k}`" for k in sorted(grupos))
        linhas.extend([
            "**Roteiros comuns**", "",
            "Para comparar opções, procure a família em "
            "[passos e validação](../../catalogo/familias.json).", "", nomes, "",
        ])

    avulsas = [grupo for grupo in por_uso.values() if len(grupo) == 1]
    if avulsas:
        linhas.extend(["## Tarefas específicas", ""])
        for grupo in avulsas:
            linhas.extend(listar(grupo, origens, escolhas))
        linhas.append("")

    for uso, grupo in por_uso.items():
        if len(grupo) > 1:
            linhas.extend([f"## {uso}", ""])
            linhas.extend(listar(grupo, origens, escolhas))
            linhas.append("")

    linhas.extend([
        "## Busca local opcional", "",
        "Na raiz do repositório, experimente a consulta abaixo.", "",
        "```sh",
        f'python -I ferramentas/buscar.py "{exemplo}" --categoria {categoria}',
        "```", "",
    ])
    return "\n".join(linhas).encode("utf-8")


def gerar():
    origens = json.loads((CATALOGO / "origens.json").read_text(encoding="utf-8"))
    familias = json.loads((CATALOGO / "familias.json").read_text(encoding="utf-8"))
    grupos = defaultdict(list)
    ids = set()
    with (CATALOGO / "skills.jsonl").open(encoding="utf-8") as arquivo:
        for linha in arquivo:
            item = json.loads(linha)
            nome = item["id"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nome) or nome in ids:
                raise ValueError(f"ID inválido ou duplicado no catálogo: {nome}")
            ids.add(nome)
            grupos[item["categoria"]].append(item)
    if grupos.keys() != CATEGORIAS.keys() or ids != origens.keys():
        raise ValueError("Confira as categorias e a correspondência das origens com o catálogo.")
    return {
        DESTINO / f"{cat}.md": pagina(cat, itens, origens, familias)
        for cat, itens in grupos.items()
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Confere as páginas sem gravar")
    args = cli.parse_args()
    paginas = gerar()
    extras = set(DESTINO.glob("*.md")) - paginas.keys()
    divergentes = []
    for arquivo, conteudo in paginas.items():
        if arquivo.resolve() != arquivo:
            cli.error("Caminho redirecionado para " + arquivo.name)
        if arquivo.is_file() and arquivo.read_bytes() == conteudo:
            continue
        if args.check:
            divergentes.append(arquivo.name)
        else:
            DESTINO.mkdir(parents=True, exist_ok=True)
            arquivo.write_bytes(conteudo)
    if extras or divergentes:
        problemas = sorted([p.name for p in extras] + divergentes)
        cli.error("Arquivos extras, ausentes ou desatualizados: " + ", ".join(problemas))
    print(f"{len(paginas)} arquivos {'conferidos' if args.check else 'gerados'}.")


if __name__ == "__main__":
    main()
