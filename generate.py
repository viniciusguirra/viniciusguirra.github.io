# -*- coding: utf-8 -*-
"""
Gerador estático do portfólio do Vinícius Guirra.
Fonte única de dados (PROJECTS/EXPERIENCE) -> index.html + projetos/*.html.
Rodar de dentro da pasta site/: python generate.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_PROJETOS = os.path.join(ROOT, "projetos")

GA_MEASUREMENT_ID = "G-6DSMZDEGWZ"  # Google Analytics 4; "" desliga o trecho
GITHUB_USER = "viniciusguirra"
LINKEDIN_URL = "https://www.linkedin.com/in/viniciusguirraanalistadedados/"
GITHUB_URL = f"https://github.com/{GITHUB_USER}"
EMAIL = "viguirra@gmail.com"
WHATSAPP_URL = "https://wa.me/5574991577266"
WHATSAPP_DISPLAY = "+55 74 99157-7266"

ICON_WHATSAPP = (
    '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20.5 11.5a8.5 8.5 0 1 1-3.8-7.1"/>'
    '<path d="M20.5 3.5 17 7"/>'
    '<path d="M8.5 10.2c.3 1.9 2.1 3.7 4 4 .8.1 1-.6 1.5-1.1.2-.2.4-.2.6-.1l1.7.9c.3.2.3.5.2.8-.4 1-1.6 1.6-2.7 1.4-2.7-.5-5.4-3.2-5.9-5.9-.2-1.1.4-2.3 1.4-2.7.3-.1.6-.1.8.2l.9 1.7c.1.2.1.4-.1.6-.5.5-1.2.7-1.1 1.5Z"/>'
    '</svg>'
)

ICON_EMAIL = (
    '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="3" y="5" width="18" height="14" rx="2"/>'
    '<path d="m4 7 8 6 8-6"/>'
    '</svg>'
)

# ---------------------------------------------------------------------------
# DADOS — cada projeto foi verificado no repositório público antes de entrar aqui
# ---------------------------------------------------------------------------
PROJECTS = [
    {
        "slug": "guirra-solution",
        "cat": "Fintech · Conciliação Financeira",
        "title": "Guirra Solution — Plataforma de Conciliação Financeira",
        "summary": "Pipeline Python que concilia 4 bases de meios de pagamento em 11 módulos, com dashboard interativo e relatório executivo.",
        "badge": "Dados fictícios",
        "repo": "guirra-solution",
        "demo": None,
        "stack": ["Python", "Pandas", "openpyxl", "Chart.js", "ETL", "Conciliação Financeira"],
        "problema": (
            "Simular, do zero, a operação de conciliação de uma adquirente de meios de pagamento: "
            "cruzar transações entre o sistema interno (ERP) e o extrato da adquirente, calcular MDR "
            "contratado vs. cobrado, monitorar chargebacks e aging de disputas, e calcular recebíveis "
            "líquidos. Tudo isso em 4 bases com formatos e granularidades diferentes."
        ),
        "solucao": [
            "11 módulos de conciliação (M01–M11), cada um com chave primária e secundária de cruzamento e tolerância de divergência definida",
            "Dicionário de MDR, tarifas e códigos de chargeback centralizado (M00)",
            "Pipeline orquestrador em Python/Pandas que gera Excel com 20 abas formatadas",
            "Dashboard interativo em HTML/CSS/JS puro (Chart.js), 8 abas temáticas, sem necessidade de servidor",
            "Relatório executivo com achados priorizados (crítico/alto/médio) e ação recomendada por item",
        ],
        "resultados": [
            "83.853 registros processados em 4 bases simultâneas",
            "R$ 1.494.481,18 em TPV conciliado",
            "Taxa de conciliação de 91,6% no módulo principal (M01)",
            "R$ 500.764,72 em recebíveis líquidos calculados automaticamente",
            "2.971 chargebacks com prazo vencido identificados como ponto crítico de atenção",
        ],
        "stats": [
            {"num": "83.853", "lbl": "registros processados"},
            {"num": "R$ 1,49M", "lbl": "TPV conciliado"},
            {"num": "91,6%", "lbl": "taxa de conciliação (M01)"},
            {"num": "11", "lbl": "módulos de conciliação"},
        ],
        "aprendizado": (
            "A chave de conciliação teve que ser por par de bases, não uma chave única global. Foi isso "
            "que resolveu divergências de granularidade que uma junção simples não pegaria."
        ),
        "dados_ficticios": True,
    },
    {
        "slug": "agente-indicadores-municipais",
        "cat": "Automação · IA · n8n",
        "title": "Agente de Indicadores Municipais — Automação com n8n e LLM",
        "summary": "Pipeline de automação com IA para consultores de indicadores educacionais municipais: planilha bagunçada vira apresentação executiva em minutos.",
        "badge": None,
        "repo": None,
        "demo": None,
        "stack": ["n8n", "Docker", "MCP", "Groq (Llama 3.3)", "Google Drive/Sheets/Slides API", "Automação de ETL"],
        "problema": (
            "Consultores de indicadores municipais rodam entre prefeituras o dia inteiro, muitas vezes sem "
            "internet estável, e precisam entregar diagnósticos confiáveis para embasar pedido de recursos. "
            "O gargalo não é falta de dado, é o tempo para transformar planilha bagunçada em apresentação "
            "que um gestor entende de bate-olho."
        ),
        "solucao": [
            "Consultor sobe o arquivo (CSV, XLSX ou JSON, em qualquer formato que a secretaria enviar) no Google Drive",
            "4 workflows no n8n self-hosted (Docker), integrado a LLM via MCP: ingestão/normalização, geração de indicadores por componente curricular (Leitura, Matemática, Escrita, Fluência), relatório narrativo via Groq (Llama 3.3), e apresentação executiva via Google Slides API com template de 60 placeholders",
            "Cada etapa tem validação determinística: a IA não inventa número, só narra o que já foi calculado",
        ],
        "resultados": [
            "Migração de n8n Cloud para Docker após crashes de memória em lotes grandes",
            "Resolução de bugs de fragmentação de credenciais e rate limit do Groq",
            "Troca de arquitetura de AI Agent para Basic LLM Chain para contornar limitação de rate limit: decisão de engenharia, não só configuração",
        ],
        "stats": [],
        "aprendizado": (
            "Separar 'cálculo determinístico' de 'narrativa gerada por IA' em etapas distintas do workflow "
            "é o que garante que o relatório final nunca tenha um número inventado pela IA."
        ),
        "dados_ficticios": False,
        "no_repo_reason": "Projeto de consultoria — o workflow roda em infraestrutura própria e não tem repositório de código público (é configuração de n8n, não um app tradicional).",
    },
    {
        "slug": "churn-crm-delivery",
        "cat": "Data Science · Churn",
        "title": "Análise de Churn — CRM de App de Delivery",
        "summary": "Pipeline de SQL a modelo preditivo de Churn, com dashboard interativo em Streamlit para apresentação dos resultados.",
        "badge": None,
        "repo": "churn_crm_analise",
        "demo": None,
        "stack": ["Python", "SQL", "Scikit-learn", "Plotly", "Streamlit", "Sweetviz"],
        "problema": (
            "Entender por que clientes deixam de usar um app de delivery, a partir de dados transacionais "
            "e de cadastro, e construir um modelo capaz de estimar a probabilidade de Churn."
        ),
        "solucao": [
            "Conexão via DBeaver, join de fato_churn e dim_clientes, limpeza e criação de variáveis (ex: dias_sem_transacionar)",
            "Análise exploratória com Plotly Express e visualização prévia com Sweetviz",
            "Análise de Information Value no Excel para medir influência de cada variável no Churn",
            "Modelo de Regressão Logística com Scikit-learn, avaliado por acurácia, matriz de confusão e relatório de classificação",
            "Dashboard interativo em Streamlit para apresentar os resultados de forma navegável",
        ],
        "resultados": [
            "Pipeline completo, do SQL bruto ao dashboard, documentado e reprodutível",
            "Identificação de dias_sem_transacionar como variável de maior poder preditivo",
        ],
        "stats": [],
        "aprendizado": (
            "Information Value calculado antes de qualquer modelagem evita gastar tempo treinando modelo "
            "em cima de variável que não carrega sinal nenhum sobre o problema."
        ),
        "dados_ficticios": False,
    },
    {
        "slug": "kmeans-fintech",
        "cat": "Machine Learning · Fintech",
        "title": "Clusterização K-Means em Fintech",
        "summary": "Segmentação de clientes de uma fintech por renda e idade, ligando cada cluster à taxa de pagamento de dívidas.",
        "badge": "Dados anonimizados",
        "repo": "k-means_Fintech",
        "demo": None,
        "stack": ["Python", "K-Means", "Scikit-learn", "Análise Exploratória"],
        "problema": (
            "Identificar perfis distintos de clientes de uma fintech (renda presumida e idade) e entender "
            "como cada perfil se relaciona com a taxa de pagamento de dívidas, para orientar decisões "
            "estratégicas de cobrança e retenção."
        ),
        "solucao": [
            "Tratamento de nulos/duplicados e padronização das variáveis numéricas",
            "Análise exploratória com gráficos de dispersão para identificar padrões iniciais",
            "Método do Cotovelo (Elbow Method) para definir o número ideal de clusters (K=3)",
            "Caracterização de cada cluster por renda, idade e taxa de pagamento",
        ],
        "resultados": [
            "3 perfis de cliente claramente diferenciados por renda e idade",
            "Recomendações estratégicas específicas por cluster para melhorar taxa de pagamento",
        ],
        "stats": [],
        "aprendizado": (
            "O Método do Cotovelo evitou dois erros comuns: cluster demais, que perde interpretação, ou "
            "cluster de menos, que esconde perfis diferentes dentro do mesmo grupo."
        ),
        "dados_ficticios": False,
        "note_lgpd": "Dados anonimizados, inclusive o nome da empresa, seguindo diretrizes de LGPD.",
    },
    {
        "slug": "perfil-clientes",
        "cat": "Analytics · Investimentos",
        "title": "Estudo do Perfil dos Clientes",
        "summary": "Um banco selecionou clientes para uma campanha de venda de investimento. Analisei quem eram esses clientes antes de qualquer modelo.",
        "badge": None,
        "repo": "Estudo-do-Perfil-dos-Clientes",
        "demo": None,
        "stack": ["Excel", "EDA", "Estatística descritiva/frequentista"],
        "problema": (
            "Um banco montou uma campanha para vender um produto de investimento e selecionou um grupo de "
            "clientes para abordar. Antes de qualquer coisa, precisava entender quem era esse grupo: "
            "idade, profissão, estado civil, formação, situação de crédito e uso de hipoteca ou empréstimo."
        ),
        "solucao": [
            "Análise exploratória sobre idade, profissão, estado civil e formação dos clientes selecionados",
            "Cruzamento com situação de crédito (hipoteca, empréstimo, inadimplência) e saldo em conta corrente",
            "Levantamento de quantas ligações foram necessárias até obter resposta de cada cliente",
        ],
        "resultados": [
            "76% dos clientes trabalham como administrador, operário, técnico ou em serviços gerais",
            "56% são casados, e 62% têm até o ensino médio",
            "84% têm até R$ 3.000 disponíveis em conta corrente, e só 2% têm mais de R$ 10.000",
            "99% dos clientes selecionados não são devedores",
            "82% precisaram de só 1 a 3 ligações até dar uma resposta sobre a compra do título",
        ],
        "stats": [
            {"num": "76%", "lbl": "em cargos administrativos/operacionais"},
            {"num": "56%", "lbl": "são casados"},
            {"num": "84%", "lbl": "até R$3.000 em conta corrente"},
            {"num": "99%", "lbl": "não são devedores"},
        ],
        "aprendizado": (
            "O achado mais útil não veio de nenhum modelo: veio de perceber que a maioria dos clientes "
            "selecionados pra campanha tinha pouco saldo disponível pra investir. Antes de otimizar a "
            "abordagem de venda, valia perguntar como esse grupo foi escolhido em primeiro lugar."
        ),
        "dados_ficticios": False,
    },
    {
        "slug": "qualidade-central-atendimento",
        "cat": "People Analytics · Machine Learning",
        "title": "Qualidade na Central de Atendimento",
        "summary": "Modelo preditivo (CatBoost) para identificar os fatores mais associados ao bom desempenho de agentes de Contact Center.",
        "badge": None,
        "repo": "Qualidade-na-Central-de-Atendimento",
        "demo": None,
        "stack": ["Python", "CatBoost", "Scikit-learn", "Shap", "Statsmodels"],
        "problema": (
            "Uma empresa de Contact Center queria entender quais características dos agentes contratados "
            "(coletadas via Survey Monkey no processo seletivo) estão mais associadas a bom desempenho "
            "seis meses depois, para melhorar recrutamento e treinamento."
        ),
        "solucao": [
            "ETL dos dados de survey de contratação",
            "Modelagem preditiva com CatBoost, avaliada por Accuracy, ROC AUC, Precision, Recall e F1",
            "Interpretação de importância de variáveis com Shap",
        ],
        "resultados": [
            "ROC AUC de 72,78% e F1 Score de 73,26%",
            "Disponibilidade para trabalho remoto e experiência prévia com vendas entre as variáveis mais associadas a bom desempenho",
            "Recomendações concretas de ajuste no processo de recrutamento e treinamento",
        ],
        "stats": [
            {"num": "72,78%", "lbl": "ROC AUC"},
            {"num": "73,26%", "lbl": "F1 Score"},
        ],
        "aprendizado": (
            "Shap foi o que tornou o modelo defensável pro time de RH. Não bastava prever, precisava "
            "explicar por que cada variável pesava na decisão de contratação."
        ),
        "dados_ficticios": False,
        "note_lgpd": "Realizado em parceria com a Escola de Dados Preditiva.ai.",
    },
]

# Galeria de dashboards do portfólio antigo — sem repositório/case por trás da maioria,
# por isso é uma galeria simples (imagem + título), não páginas de detalhe como em PROJECTS.
DASHBOARDS = [
    {
        "img": "dashboard-ecommerce.jpg",
        "title": "Dashboard E-commerce",
        "desc": "Dashboard de e-commerce a partir da base pública da Olist: dataframes integrados, métricas e medidas em DAX, tratamento em Python e Power Query.",
    },
    {
        "img": "analise-campanha.jpg",
        "title": "Análise de Campanha",
        "desc": "Dashboard no Looker Studio pra acompanhar campanhas de marketing ao longo do tempo, com filtros dinâmicos por campanha e período.",
    },
    {
        "img": "eleicoes-2020.jpg",
        "title": "Eleições 2020 — Piemonte Norte da Bahia",
        "desc": "Resultados das eleições de 2020 em 9 cidades da região, com votos de prefeito e vereador, zona urbana/rural e por local de votação.",
    },
    {
        "img": "people-analytics.jpg",
        "title": "People Analytics",
        "desc": "Painel dinâmico com indicadores de força de trabalho: headcount, contratações, demissões, turnover e salário médio.",
    },
    {"img": "dashboard-vendas.jpg", "title": "Dashboard de Vendas"},
    {
        "img": "financas-saude.jpg",
        "title": "Finanças e Saúde",
        "desc": "Gestão financeira e operacional de atendimentos de fonoaudiologia, com dados anonimizados para preservar a privacidade dos pacientes.",
    },
    {"img": "dashboard-logistica-1.jpg", "title": "Dashboard de Logística"},
    {"img": "dashboard-logistica-2.jpg", "title": "Dashboard de Logística"},
    {
        "img": "turnover.jpg",
        "title": "Turnover",
        "desc": "Análise exploratória de dados de RH com foco em entender e reduzir o turnover de funcionários em uma empresa de tecnologia.",
    },
]

EXPERIENCE = [
    {
        "date": "Fev/2026 — Atual",
        "role": "Consultor de Dados e Automação (Independente)",
        "co": "Data Verso",
        "desc": "Agentes de IA por voz e texto, automação com n8n integrado a LLMs via MCP, e Claude Skills autorais.",
    },
    {
        "date": "Set/2024 — Fev/2026",
        "role": "Analista de Dados / Implementation Specialist",
        "co": "Simetrik",
        "desc": "ETL e conciliação financeira de alta criticidade para clientes como Hotmart e Casas Bahia, com integrações JSON para SAP.",
    },
    {
        "date": "Set/2023 — Set/2024",
        "role": "Analista de Dados (Freelancer)",
        "co": "Data Verso",
        "desc": "Dashboards e protótipos com Python, GCP, SQL e Power BI para clientes sem time de dados estruturado.",
    },
    {
        "date": "Abr/2021 — Mai/2023",
        "role": "Senior People Analytics",
        "co": "INTERA Talent Hacking",
        "desc": "Recuperação de contas críticas, análise de métricas de funil de recrutamento e dashboards para liderança.",
    },
]

# ---------------------------------------------------------------------------
# TEMPLATES
# ---------------------------------------------------------------------------

def analytics():
    if not GA_MEASUREMENT_ID:
        return ""
    return f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_MEASUREMENT_ID}');
</script>
"""


def head(title, desc, depth=0):
    prefix = "../" if depth else ""
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
{analytics()}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/style.css">
</head>
<body>
"""

def nav(depth=0, detail=False):
    prefix = "../" if depth else ""
    home = f"{prefix}index.html"
    if detail:
        links = f'<a href="{home}" class="back">&larr; Voltar ao portfólio</a>'
    else:
        links = f"""<a href="#sobre">Sobre</a>
      <a href="#projetos">Projetos</a>
      <a href="#dashboards">Dashboards</a>
      <a href="#trajetoria">Trajetória</a>
      <a href="#curriculo">Currículo</a>
      <a href="#contato">Contato</a>"""
    return f"""<nav class="nav">
  <div class="wrap">
    <a href="{home}" class="nav-logo">Vinícius <span>Guirra</span></a>
    <button class="nav-toggle" aria-label="Abrir menu" aria-expanded="false">&#9776;</button>
    <div class="nav-links">
      {links}
    </div>
  </div>
</nav>
"""

def footer(depth=0):
    return f"""<footer>
  <div class="wrap">
    <p>&copy; 2026 Vinícius Guirra Oliveira &middot; Feito com HTML, CSS e um pouco de céu do sertão.</p>
  </div>
</footer>
<script src="{"../" if depth else ""}js/main.js"></script>
</body>
</html>
"""

def tag_list(items, cls="tag"):
    return "".join(f'<span class="{cls}">{i}</span>' for i in items)


def project_card(p):
    badge = f'<span class="card-badge">{p["badge"]}</span>' if p.get("badge") else ""
    if p["repo"]:
        action = f'<a class="card-link" href="https://github.com/{GITHUB_USER}/{p["repo"]}" target="_blank" rel="noopener">Ver código &rarr;</a>'
    else:
        action = '<span class="no-repo-badge">Sem repositório público</span>'
    return f"""<div class="card reveal">
  <div class="card-head">
    <div class="card-cat">{p["cat"]}</div>
    {badge}
  </div>
  <h3>{p["title"]}</h3>
  <p>{p["summary"]}</p>
  <div class="card-tags">{tag_list(p["stack"][:4])}</div>
  <div class="card-actions">
    <a class="btn btn-ghost btn-sm" href="projetos/{p["slug"]}.html">Ver detalhes</a>
    {action}
  </div>
</div>
"""


def dash_card(d):
    desc_html = f'<p>{d["desc"]}</p>' if d.get("desc") else ""
    return f"""<div class="dash-card reveal">
  <div class="dash-thumb">
    <img src="assets/dashboards/{d["img"]}" alt="{d["title"]}" loading="lazy">
  </div>
  <h3>{d["title"]}</h3>
  {desc_html}
</div>
"""


def timeline_item(e):
    return f"""<div class="timeline-item reveal">
  <div class="timeline-date">{e["date"]}</div>
  <h3>{e["role"]}</h3>
  <div class="role-co">{e["co"]}</div>
  <p class="desc">{e["desc"]}</p>
</div>
"""


def build_index():
    projects_html = "\n".join(project_card(p) for p in PROJECTS)
    dashboards_html = "\n".join(dash_card(d) for d in DASHBOARDS)
    timeline_html = "\n".join(timeline_item(e) for e in EXPERIENCE)

    html = head(
        "Vinícius Guirra — Analista de Dados & Automação com IA",
        "Portfólio de Vinícius Guirra: projetos de dados, automação e agentes de IA.",
    )
    html += nav()
    html += f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="reveal in">
      <span class="eyebrow">Analista de Dados · Automação com IA</span>
      <h1>Transformo dados dispersos em <span class="accent">decisões confiáveis</span>.</h1>
      <p class="hero-desc">
        Economista, hoje analista de dados. Construo pipelines em Python e SQL, dashboards em Power BI
        e agentes de automação com n8n e LLMs.
      </p>
      <div class="hero-actions">
        <a href="#projetos" class="btn btn-primary">Ver projetos</a>
        <a href="assets/curriculo-vinicius-guirra.pdf" class="btn btn-ghost" download>Baixar currículo</a>
      </div>
      <div class="hero-social">
        <a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub</a>
        <a href="{LINKEDIN_URL}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{WHATSAPP_URL}" target="_blank" rel="noopener">WhatsApp</a>
        <a href="mailto:{EMAIL}">E-mail</a>
      </div>
    </div>
    <div class="hero-card reveal">
      <div class="hero-photo-stage">
        <span class="halo"></span>
        <span class="orbit orbit-1"><span class="star s1"></span><span class="star s2"></span></span>
        <span class="orbit orbit-2"><span class="star s3"></span></span>
        <div class="hero-photo-inner">
          <span class="sweep"></span>
          <img class="hero-photo" src="assets/foto-vinicius.jpg" alt="Foto de Vinícius Guirra" width="248" height="248">
        </div>
      </div>
      <span class="pill">Disponível para oportunidades</span>
      <h3>Dados com contexto de negócio</h3>
      <p>Economista, com experiência em conciliação financeira, BI e automação com IA generativa.</p>
      <div class="tag-row">
        {tag_list(["Python", "SQL", "Power BI", "n8n", "LLMs / IA Generativa", "ETL", "Git"])}
      </div>
    </div>
  </div>
</section>

<section id="sobre">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Sobre mim</span>
      <h2>Da conciliação financeira ao agente de IA.</h2>
    </div>
    <div class="about-body reveal">
      <p>
        Comecei em <strong>Ciências Econômicas</strong> e cheguei aos dados pela via prática: conciliação
        bancária, indicadores de recrutamento, dashboards que times sem estrutura de dados nunca tinham
        visto antes. Na <strong>Simetrik</strong>, atuei com ETL e conciliação financeira de alta
        criticidade para clientes como Hotmart e Casas Bahia.
      </p>
      <p>
        Hoje também desenvolvo <strong>agentes de automação com IA</strong>: n8n self-hosted integrado a
        LLMs via MCP, Claude Code no dia a dia. A IA acelera a execução, mas quem valida o resultado e
        toma a decisão de negócio sou eu.
      </p>
    </div>
  </div>
</section>

<section id="projetos">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Projetos em destaque</span>
      <h2>Projetos pensados para mostrar problema, solução e resultado.</h2>
      <p>Cada projeto abaixo tem uma página própria com o raciocínio completo, não só a lista de ferramentas.</p>
    </div>
    <div class="grid-projects">
      {projects_html}
    </div>
  </div>
</section>

<section id="dashboards" class="section-alt">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Dashboards</span>
      <h2>BI aplicado a diferentes tipos de negócio.</h2>
      <p>Painéis de e-commerce, logística, RH e saúde, construídos em projetos e estudos de caso.</p>
      <button type="button" class="btn btn-ghost dash-toggle" id="dashToggle" aria-expanded="false" aria-controls="dashGrid">
        <span class="dash-toggle-label">Ver dashboards</span>
        <svg class="dash-toggle-icon" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>
      </button>
    </div>
    <div class="grid-dash" id="dashGrid" hidden>
      {dashboards_html}
    </div>
  </div>
</section>

<section id="trajetoria">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Trajetória</span>
      <h2>Experiência que conecta negócio, dados e automação.</h2>
    </div>
    <div class="timeline">
      {timeline_html}
    </div>
  </div>
</section>

<section id="curriculo" class="section-alt">
  <div class="wrap">
    <div class="cv-box reveal">
      <div>
        <h3>Currículo completo</h3>
        <p>Versão em PDF/Word com experiência detalhada, formação e stack técnico.</p>
      </div>
      <a href="assets/curriculo-vinicius-guirra.pdf" class="btn btn-primary" download>Baixar currículo &darr;</a>
    </div>
  </div>
</section>

<section id="contato">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Contato</span>
      <h2>Vamos conversar.</h2>
    </div>
    <div class="contact-grid reveal">
      <a class="contact-card" href="{WHATSAPP_URL}" target="_blank" rel="noopener">
        <div class="contact-icon">{ICON_WHATSAPP}</div>
        <div class="label">WhatsApp</div>
        <div class="value">Fale comigo &rarr;</div>
      </a>
      <a class="contact-card" href="mailto:{EMAIL}">
        <div class="contact-icon">{ICON_EMAIL}</div>
        <div class="label">E-mail</div>
        <div class="value">Enviar e-mail &rarr;</div>
      </a>
      <a class="contact-card" href="{LINKEDIN_URL}" target="_blank" rel="noopener">
        <div class="label">LinkedIn</div>
        <div class="value">in/viniciusguirraanalistadedados</div>
      </a>
      <a class="contact-card" href="{GITHUB_URL}" target="_blank" rel="noopener">
        <div class="label">GitHub</div>
        <div class="value">@{GITHUB_USER}</div>
      </a>
    </div>
  </div>
</section>
"""
    html += footer()
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_project_page(p):
    if p.get("dados_ficticios"):
        disclaimer = '<div class="disclaimer">Dados fictícios, gerados só para fins de estudo. Nenhum dado real foi usado.</div>'
    elif p.get("note_lgpd"):
        disclaimer = f'<div class="disclaimer">{p["note_lgpd"]}</div>'
    else:
        disclaimer = ""

    if p["repo"]:
        actions = f"""<a class="btn btn-primary" href="https://github.com/{GITHUB_USER}/{p['repo']}" target="_blank" rel="noopener">Ver código no GitHub</a>"""
        side_repo = f"""<h3>Repositório</h3>
      <p style="color:var(--text-2);font-size:0.9rem;margin-bottom:16px;">github.com/{GITHUB_USER}/{p['repo']}</p>"""
    else:
        actions = ""
        side_repo = f'<p class="no-repo-note">{p.get("no_repo_reason", "Sem repositório de código público associado a este projeto.")}</p>'

    stats_html = ""
    if p["stats"]:
        boxes = "".join(f'<div class="stat-box"><div class="num">{s["num"]}</div><div class="lbl">{s["lbl"]}</div></div>' for s in p["stats"])
        stats_html = f'<div class="stat-grid">{boxes}</div>'

    solucao_html = "".join(f"<li>{s}</li>" for s in p["solucao"])
    resultados_html = "".join(f"<li>{r}</li>" for r in p["resultados"]) if p["resultados"] else ""

    resultados_block = ""
    if resultados_html:
        resultados_block = f"""<div class="detail-block reveal">
        <h2>Resultados</h2>
        <ul>{resultados_html}</ul>
        {stats_html}
      </div>"""

    html = head(f"{p['title']} — Vinícius Guirra", p["summary"], depth=1)
    html += nav(depth=1, detail=True)
    html += f"""
<section class="detail-hero">
  <div class="wrap reveal in">
    <div class="card-cat">{p["cat"]}</div>
    <h1>{p["title"]}</h1>
    <div class="detail-meta">{tag_list(p["stack"])}</div>
    <div class="detail-actions">{actions}</div>
    {disclaimer}
  </div>
</section>

<section style="padding-top:0;">
  <div class="wrap detail-body">
    <div>
      <div class="detail-block reveal">
        <h2>O problema</h2>
        <p>{p["problema"]}</p>
      </div>
      <div class="detail-block reveal">
        <h2>O que foi construído</h2>
        <ul>{solucao_html}</ul>
      </div>
      {resultados_block}
      <div class="callout reveal">
        <div class="callout-label">Aprendizado principal</div>
        <p>{p["aprendizado"]}</p>
      </div>
    </div>
    <aside class="detail-side reveal">
      <h3>Stack técnica</h3>
      <div class="tag-row">{tag_list(p["stack"])}</div>
      {side_repo}
    </aside>
  </div>
</section>
"""
    html += footer(depth=1)
    with open(os.path.join(OUT_PROJETOS, f"{p['slug']}.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_404():
    html = head("Página não encontrada — Vinícius Guirra", "Página não encontrada.")
    html += nav()
    html += """
<section style="padding:140px 0; text-align:center;">
  <div class="wrap reveal in">
    <h1>404</h1>
    <p class="hero-desc" style="margin:20px auto;">Essa página não existe (ou mudou de endereço).</p>
    <a href="index.html" class="btn btn-primary">Voltar ao portfólio</a>
  </div>
</section>
"""
    html += footer()
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    os.makedirs(OUT_PROJETOS, exist_ok=True)
    build_index()
    for p in PROJECTS:
        build_project_page(p)
    build_404()
    print(f"Gerado: index.html, 404.html, e {len(PROJECTS)} páginas de projeto.")
