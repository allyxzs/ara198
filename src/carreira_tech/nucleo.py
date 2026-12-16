"""ARA 198 — Carreira em Tecnologia (núcleo).

Trilhas, portfólio e primeiras vagas: plano de 12 semanas a partir da
trilha escolhida e das horas disponíveis, nota de prontidão do
portfólio e roteiro de candidatura. Só biblioteca padrão.
"""

TRILHAS = {
    "desenvolvimento": {
        "nome": "Desenvolvimento de software",
        "descricao": "Construir sites, sistemas e aplicativos. A trilha mais ampla — e a que mais pede portfólio visível.",
        "fundamentos": ["lógica de programação", "uma linguagem (Python ou JavaScript)", "Git e GitHub", "HTML/CSS", "banco de dados básico", "APIs e HTTP"],
        "projetos": ["site pessoal com seus projetos", "CRUD completo com banco de dados", "app que consome uma API pública", "clone simplificado de algo que você usa"],
        "vagas": ["desenvolvedor(a) júnior", "estágio em desenvolvimento", "trainee de tecnologia"],
        "sinal_pronto": "3 projetos publicados com README claro e código que você sabe explicar linha a linha.",
    },
    "dados": {
        "nome": "Dados e análise",
        "descricao": "Transformar planilhas e bancos em respostas: relatórios, gráficos e decisões.",
        "fundamentos": ["planilhas avançadas", "SQL", "Python com pandas (ou equivalente)", "estatística básica", "visualização de dados", "comunicação de resultados"],
        "projetos": ["análise de dados públicos da sua cidade", "dashboard de um tema que você ama", "limpeza de uma base bagunçada, documentada", "relatório com pergunta, método e conclusão"],
        "vagas": ["analista de dados júnior", "assistente de BI", "estágio em dados"],
        "sinal_pronto": "2 análises publicadas contando a história dos dados, não só o gráfico.",
    },
    "suporte-infra": {
        "nome": "Suporte e infraestrutura",
        "descricao": "Manter pessoas e sistemas funcionando: redes, sistemas, nuvem e atendimento técnico.",
        "fundamentos": ["hardware e sistemas operacionais", "redes (IP, DNS, DHCP)", "Linux básico", "atendimento e registro de chamados", "segurança básica", "nuvem (conceitos)"],
        "projetos": ["laboratório caseiro documentado", "guia de solução dos 10 problemas mais comuns", "scripts que automatizam tarefas repetidas", "rede doméstica mapeada e explicada"],
        "vagas": ["analista de suporte júnior", "técnico(a) de informática", "estágio em infraestrutura"],
        "sinal_pronto": "Você resolve, registra e explica — e tem um laboratório para provar.",
    },
    "design-produto": {
        "nome": "Design e produto",
        "descricao": "Desenhar experiências que as pessoas entendem: pesquisa, telas, protótipos e testes.",
        "fundamentos": ["princípios de design visual", "Figma (ou equivalente)", "pesquisa com usuários", "arquitetura da informação", "acessibilidade", "métricas de produto"],
        "projetos": ["redesenho de um app conhecido, com justificativas", "estudo de caso completo: problema → pesquisa → telas → teste", "protótipo clicável testado com 5 pessoas", "sistema de componentes simples"],
        "vagas": ["designer de produto júnior", "UX/UI designer júnior", "estágio em design"],
        "sinal_pronto": "2 estudos de caso mostrando o raciocínio, não só as telas bonitas.",
    },
    "qualidade": {
        "nome": "Qualidade e testes (QA)",
        "descricao": "Encontrar o erro antes do cliente: casos de teste, automação e olhar crítico.",
        "fundamentos": ["fundamentos de teste", "escrita de casos de teste", "Git e GitHub", "uma linguagem para automação", "APIs e ferramentas de requisição", "relato de defeitos claro"],
        "projetos": ["plano de testes de um site público", "automação de 10 fluxos críticos", "relatórios de defeito exemplares", "checklist de regressão reutilizável"],
        "vagas": ["analista de QA júnior", "testador(a) de software", "estágio em qualidade"],
        "sinal_pronto": "Você mostra defeitos bem relatados e automação rodando no seu repositório.",
    },
}

CHECKLIST_PORTFOLIO = [
    ("Currículo de 1 página, revisado", 2),
    ("Perfil profissional atualizado (ex.: LinkedIn)", 1),
    ("Portfólio publicado e acessível por link", 3),
    ("Cada projeto com README: problema, solução, como rodar", 3),
    ("Consigo explicar cada projeto sem ler o código", 2),
    ("Carta/apresentação curta adaptável por vaga", 1),
    ("Lista de 15 empresas-alvo pesquisadas", 2),
    ("Treinei responder 'fale de você' em 2 minutos", 2),
    ("Sei quanto custa meu mês (para negociar sem chute)", 1),
    ("Tenho quem indique ou revise meu material", 1),
]

FASES = [
    ("Semanas 1–3 · Fundamentos", "Estude a base da trilha com exercícios diários curtos. Meta: vocabulário e primeiros programas/peças funcionando."),
    ("Semanas 4–6 · Primeiro projeto", "Construa o projeto nº 1 do portfólio, pequeno e terminado. Terminado vale mais que ambicioso pela metade."),
    ("Semanas 7–9 · Segundo projeto + vitrine", "Segundo projeto um degrau acima e a vitrine pública: perfil, READMEs e apresentação."),
    ("Semanas 10–12 · Candidatura ativa", "Aplique para vagas toda semana, peça retorno, ajuste o material e treine entrevistas com o que aprendeu."),
]


def montar_plano(trilha, horas_semana, nivel=0, marcados=None):
    if trilha not in TRILHAS:
        raise ValueError(f"trilha desconhecida: {trilha} (use {', '.join(TRILHAS)})")
    if not (1 <= horas_semana <= 60):
        raise ValueError("horas_semana deve ficar entre 1 e 60")
    t = TRILHAS[trilha]
    total_horas = horas_semana * 12
    ritmo = ("ritmo leve: proteja a constância, não a intensidade" if horas_semana < 6
             else "ritmo sólido de quem trabalha/estuda junto" if horas_semana <= 15
             else "ritmo intenso: cuide do descanso para não abandonar na semana 5")
    marcados = marcados or [False] * len(CHECKLIST_PORTFOLIO)
    maximo = sum(p for _, p in CHECKLIST_PORTFOLIO)
    pontos = sum(p for (_, p), m in zip(CHECKLIST_PORTFOLIO, marcados) if m)
    nota = round(pontos / maximo * 100)
    faixa = ("pronto para aplicar em massa" if nota >= 80 else
             "quase lá: feche as lacunas e comece a aplicar" if nota >= 55 else
             "construa a vitrine antes de aplicar muito" if nota >= 30 else
             "comece pelo portfólio: aplicar agora rende pouco retorno")
    faltando = [item for (item, _), m in zip(CHECKLIST_PORTFOLIO, marcados) if not m]
    alertas = []
    if horas_semana < 4:
        alertas.append("Com menos de 4 h/semana, 12 semanas viram 24: ajuste a expectativa, não a autoestima.")
    if nivel >= 2:
        alertas.append("Você já tem base: pule para os projetos e candidatura, revisando fundamentos sob demanda.")
    if nota < 30:
        alertas.append("Portfólio fraco é o gargalo mais comum — é onde as próximas semanas rendem mais.")
    return {
        "trilha": trilha, "nome_trilha": t["nome"], "descricao": t["descricao"],
        "horas_semana": horas_semana, "total_horas_12_semanas": total_horas, "ritmo": ritmo,
        "fundamentos": t["fundamentos"], "projetos_portfolio": t["projetos"],
        "vagas_alvo": t["vagas"], "sinal_pronto": t["sinal_pronto"],
        "fases": [{"fase": f, "descricao": d, "horas": horas_semana * 3} for f, d in FASES],
        "prontidao": {"nota": nota, "pontos": pontos, "maximo": maximo, "faixa": faixa, "faltando": faltando},
        "alertas": alertas,
    }


def demo():
    plano = montar_plano("desenvolvimento", 10, nivel=1,
                         marcados=[True, True, True, False, True, False, False, False, True, False])
    return {
        "agente": "ara198", "data_referencia": "2026-12-16",
        "trilhas": {k: {"nome": v["nome"], "descricao": v["descricao"]} for k, v in TRILHAS.items()},
        "checklist_portfolio": [{"item": i, "peso": p} for i, p in CHECKLIST_PORTFOLIO],
        "plano_exemplo": plano,
        "ressalva": "Orientação educacional geral: mercado, salários e requisitos variam por cidade e momento. Nenhum plano garante vaga — ele organiza o esforço onde ele rende mais.",
    }


def grafico_svg():
    barras = []
    for i, horas in enumerate([4, 6, 10, 15, 20, 30]):
        total = horas * 12
        alt = total / 360 * 220
        x = 90 + i * 105
        cor = "#fb7185" if horas == 10 else "#e11d48"
        barras.append(
            f'<rect x="{x}" y="{300-alt:.1f}" width="64" height="{alt:.1f}" rx="8" fill="{cor}"/>'
            f'<text x="{x+32}" y="{288-alt:.1f}" fill="#ffe4e6" font-size="15" text-anchor="middle">{total}h</text>'
            f'<text x="{x+32}" y="330" fill="#c9a3ad" font-size="14" text-anchor="middle">{horas}h/sem</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="380" viewBox="0 0 760 380">
<rect width="760" height="380" rx="18" fill="#1c0f14"/>
<text x="40" y="48" fill="#fff1f2" font-family="sans-serif" font-size="22" font-weight="bold">Horas acumuladas em 12 semanas, por ritmo semanal</text>
<text x="40" y="74" fill="#c9a3ad" font-family="sans-serif" font-size="14">plano do ARA 198 · destaque: 10 h/semana = 120 h de trilha</text>
{''.join(barras)}
<line x1="60" y1="300" x2="720" y2="300" stroke="#4a2432" stroke-width="2"/>
<text x="40" y="362" fill="#c9a3ad" font-family="sans-serif" font-size="13">Constância vence intensidade: 6 h toda semana ganham de 30 h num fim de semana só.</text>
</svg>
'''
