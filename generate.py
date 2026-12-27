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

_NOTE = "Sistema de cliente, em uso. O repositório é privado."
_NOTE_PROD = "Sistema de cliente, em uso. O repositório é privado."
_CLIENT = ("Cliente: consultoria de gestão pública que atende dezenas de municípios. "
           "Nome, regras de negócio e dados do cliente não aparecem nesta página.")

NEW_PROJECTS = [
    {
        "slug": "assistente-municipal",
        "cat": "IA aplicada · Claude",
        "title": "Assistente de consulta municipal",
        "summary": "A equipe pergunta sobre um município e o Claude responde lendo só os documentos dele, e mostra de onde tirou a informação. A resposta ao prefeito, que levava horas ou dias, agora sai em minutos.",
        "badge": "Em uso",
        "repo": None, "demo": None,
        "stack": ["Claude (Team, Projects, Skills)", "API da Anthropic", "React", "TypeScript",
                  "Supabase", "Google Drive e Sheets"],
        "problema": (
            "A consultoria acompanha dezenas de municípios. Quando um prefeito pedia um número, o consultor tinha que "
            "abrir a planilha certa, achar a aba e conferir a linha. Muitas vezes ele estava em campo, no celular e com "
            "internet ruim, e a resposta demorava horas ou dias. Uma IA respondendo de memória também não servia, porque "
            "um número errado dito a um prefeito pode custar a relação comercial."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "A resposta ao prefeito passou de horas ou dias para minutos",
            "Nos dois primeiros meses, a direção e a equipe fizeram 135 perguntas",
            "134 de 165 respostas trouxeram a fonte",
        ],
        "stats": [
            {"num": "50", "lbl": "municípios na base"},
            {"num": "135", "lbl": "perguntas da equipe em dois meses"},
            {"num": "81%", "lbl": "das respostas com a fonte citada"},
        ],
        "aprendizado": (
            "O prefeito não recebe resposta direto da IA. Ela prepara, e alguém da equipe confere antes de enviar."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT,
        "no_repo_reason": _NOTE_PROD,
    },
    {
        "slug": "sistema-contratos-whatsapp",
        "cat": "Sistemas · Supabase",
        "title": "Sistema de contratos e WhatsApp oficial",
        "summary": "Troquei uma planilha de 47 abas por um sistema de contratos e coloquei no ar o WhatsApp oficial da empresa.",
        "badge": "Em uso",
        "repo": None, "demo": None,
        "stack": ["React", "TypeScript", "Supabase", "API do WhatsApp (Meta)"],
        "problema": (
            "O controle de contratos ficava numa planilha de 47 abas, editada à mão. Como a situação de cada contrato era "
            "digitada, um contrato vencido podia continuar aparecendo como vigente. Notas, pagamentos e renovações "
            "dependiam de alguém lembrar, e as mensagens para as prefeituras saíam de WhatsApp pessoal."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "O sistema novo apontou os mesmos 103 alertas que a planilha antiga",
            "As notas fiscais entram sozinhas, duas vezes por dia. Já são 410 notas conferidas com as parcelas",
            "Ficou mais fácil ver onde os contratos paravam, e levei isso para o cliente",
        ],
        "stats": [
            {"num": "47", "lbl": "abas de planilha substituídas"},
            {"num": "103", "lbl": "alertas iguais aos da planilha"},
            {"num": "410", "lbl": "notas fiscais conferidas"},
        ],
        "aprendizado": (
            "Antes de melhorar qualquer coisa, conferi se o sistema novo dava o mesmo resultado que o antigo. "
            "Depois disso fiquei seguro para mudar o resto."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT,
        "no_repo_reason": _NOTE_PROD,
    },
    {
        "slug": "gerador-receitas-simulador",
        "cat": "Dados · Python · Educação pública",
        "title": "Gerador de receitas da educação e simulador de treino",
        "summary": "Um programa em Python calcula a receita da educação de cada município pelas normas oficiais. Junto dele, um simulador web treina as secretarias no preenchimento do Censo Escolar.",
        "badge": "Em uso",
        "repo": None, "demo": None,
        "stack": ["Python", "pandas", "Excel", "Supabase", "HTML/CSS/JS"],
        "problema": (
            "Prefeitos e secretários querem saber quanto o município vai receber para a educação, de onde vem cada parte e "
            "o que muda no ano seguinte. A conta era feita à mão, com normas que mudam no meio do ano. Outro problema era o "
            "Censo Escolar. Preenchimento errado faz o município perder dinheiro, e as escolas não tinham onde treinar."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "Receita de cada município com a composição e a projeção do ano seguinte. Quando a norma muda, refaço em minutos",
            "Simulador no ar, com acesso separado para cada município atendido",
        ],
        "stats": [],
        "aprendizado": (
            "Como a norma muda no meio do ano, preciso saber de qual versão saiu cada número."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT + " O método de cálculo também fica de fora.",
        "no_repo_reason": _NOTE_PROD,
    },
    {
        "slug": "monitor-de-normas",
        "cat": "Automação · IA · Apps Script",
        "title": "Monitor de normas",
        "summary": "Acompanha todo dia as fontes oficiais que mexem na receita da educação dos municípios, separa o que é norma nova e entrega um resumo com o trecho original.",
        "badge": "Em uso",
        "repo": None, "demo": None,
        "stack": ["Google Apps Script", "Google Sheets", "Claude"],
        "problema": (
            "Portarias e notas técnicas federais e estaduais mudam o que cada município vai receber para a educação, às vezes "
            "no meio do ano. A equipe ficava sabendo tarde, por acaso ou porque alguém do município perguntou. Ninguém consegue "
            "ler o Diário Oficial inteiro todo dia, e mandar uma IA ler tudo sai caro e dá erro."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "Em uso desde 01/10/2026, sem custo de servidor",
            "No teste, achou 9 de 9 normas que a equipe já conhecia",
            "Todo resumo traz o trecho original para conferir",
        ],
        "stats": [{"num": "9 de 9", "lbl": "normas conhecidas encontradas"}, {"num": "2x", "lbl": "consultas por dia"}],
        "aprendizado": (
            "Nem toda etapa precisa de IA. E resumo de norma eu só aceito se der para conferir no texto original."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT,
        "no_repo_reason": _NOTE,
    },
    {
        "slug": "gerador-censo",
        "cat": "Dados · Python · Excel",
        "title": "Gerador do Censo Escolar por município",
        "summary": "Pega os relatórios do Censo Escolar de cada escola e monta as planilhas de cálculo do município. Os números passam por uma conferência separada antes da entrega.",
        "badge": "Em uso",
        "repo": None, "demo": None,
        "stack": ["Python", "pandas", "Excel"],
        "problema": (
            "As planilhas de matrículas que embasam a receita eram montadas à mão, escola por escola, para cada município. "
            "Os arquivos exportados vinham com defeito, como campo em branco e arquivo na pasta errada. "
            "O modelo da planilha também tinha fórmulas contando a menos."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "Planilhas de 47 municípios geradas",
            "Nenhuma diferença nos municípios que passaram pela conferência",
            "Corrigi as fórmulas do modelo antes de automatizar",
            "Funciona como um programa comum do Windows, sem precisar saber programar",
        ],
        "stats": [{"num": "47", "lbl": "municípios gerados"}, {"num": "0", "lbl": "diferenças na conferência"}],
        "aprendizado": (
            "Se eu tivesse automatizado a planilha como ela veio, teria espalhado o erro das fórmulas para todos os municípios."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT,
        "no_repo_reason": _NOTE,
    },
    {
        "slug": "busca-ativa-evasao",
        "cat": "Dados · Educação · LGPD",
        "title": "Busca ativa de evasão escolar",
        "summary": "Cruzei três bases para achar os alunos que não se matricularam no ano seguinte e separar quem mudou de escola, quem concluiu e quem precisa ser procurado.",
        "badge": "Entregue",
        "repo": None, "demo": None,
        "stack": ["Python", "pandas", "Excel"],
        "problema": (
            "A rede municipal precisava saber quais alunos sumiram de um ano para o outro, porque a lei obriga a procurar "
            "e comunicar o Conselho Tutelar. As informações estavam em três bases, com nomes escritos de formas diferentes "
            "e códigos que não batiam."
        ),
        "fluxo": [],
        "solucao": [],
        "resultados": [
            "Mais de 15 mil alunos conferidos e separados por situação",
            "Lista de busca entregue à rede, aluno por aluno",
            "Os totais batem com o sistema oficial em todas as escolas",
            "O painel compartilhado não mostra dados pessoais",
        ],
        "stats": [{"num": "+15 mil", "lbl": "alunos conferidos"}, {"num": "5", "lbl": "situações por aluno"}],
        "aprendizado": (
            "A primeira lista assustava. Depois de tirar quem só tinha mudado de escola, "
            "ela ficou de um tamanho que a rede consegue procurar."
        ),
        "dados_ficticios": False,
        "mostrar_solucao": False,
        "note_lgpd": _CLIENT + " Nenhum dado de aluno ou do município aparece aqui.",
        "no_repo_reason": _NOTE,
    },
]

# ---------------------------------------------------------------------------
# DADOS — cada projeto foi verificado no repositório público antes de entrar aqui
# ---------------------------------------------------------------------------
PROJECTS = NEW_PROJECTS + [
    {
        "slug": "guirra-solution",
        "cat": "Fintech · Conciliação Financeira",
        "title": "Guirra Solution, plataforma de conciliação financeira",
        "summary": "Projeto em Python que concilia 4 bases de meios de pagamento e gera um dashboard e um relatório.",
        "badge": "Dados fictícios",
        "repo": "guirra-solution",
        "demo": None,
        "stack": ["Python", "Pandas", "openpyxl", "Chart.js", "ETL", "Conciliação Financeira"],
        "problema": (
            "Eu quis simular a conciliação de uma empresa de meios de pagamento: comparar as vendas do sistema interno com o extrato, a taxa contratada com a cobrada, acompanhar as contestações e calcular o valor a receber."
        ),
        "solucao": [
            "11 módulos de conciliação em Python",
            "Uma planilha Excel com 20 abas",
            "Dashboard interativo com 8 abas",
            "Relatório com os problemas por prioridade e uma ação recomendada para cada um",
        ],
        "resultados": [
            "83.853 registros processados nas 4 bases",
            "R$ 1.494.481,18 em vendas analisadas",
            "Taxa de conciliação de 91,6% no módulo principal",
            "R$ 500.764,72 em valores a receber calculados",
            "2.971 contestações com prazo vencido, marcadas como ponto crítico",
        ],
        "stats": [
            {"num": "83.853", "lbl": "registros processados"},
            {"num": "R$ 1,49M", "lbl": "em vendas analisadas"},
            {"num": "91,6%", "lbl": "taxa de conciliação"},
            {"num": "11", "lbl": "módulos de conciliação"},
        ],
        "aprendizado": (
            "Cada par de bases precisou de uma regra própria de comparação. Com uma regra só para todas, alguma divergência passaria."
        ),
        "dados_ficticios": True,
    },
    {
        "slug": "agente-indicadores-municipais",
        "cat": "Automação · IA · n8n",
        "title": "Agente de indicadores municipais",
        "summary": "Automação para consultores de indicadores educacionais. Eles sobem a planilha como ela veio da secretaria e recebem uma apresentação executiva em minutos.",
        "badge": None,
        "repo": None,
        "demo": None,
        "stack": ["n8n", "Docker", "Groq (Llama 3.3)", "Google Drive, Sheets e Slides"],
        "problema": (
            "Consultores de indicadores municipais passam o dia entre prefeituras, muitas vezes sem internet estável, e "
            "precisam entregar diagnósticos confiáveis para embasar pedido de recursos. Os dados eles já têm. O que demora é "
            "transformar uma planilha bagunçada numa apresentação que o gestor entenda rápido."
        ),
        "solucao": [
            "O consultor envia a planilha pelo Google Drive",
            "A automação calcula os indicadores e monta o relatório e a apresentação",
            "A IA só escreve o texto, com os números já calculados",
        ],
        "resultados": [
            "A apresentação fica pronta em minutos",
            "Aceita a planilha no formato que a secretaria enviar",
        ],
        "stats": [],
        "aprendizado": (
            "Deixei o cálculo separado do texto da IA, para ela não colocar um número inventado no relatório."
        ),
        "dados_ficticios": False,
        "no_repo_reason": "Projeto de consultoria, sem repositório público.",
    },
    {
        "slug": "churn-crm-delivery",
        "cat": "Data Science · Churn",
        "title": "Análise de churn no CRM de um app de delivery",
        "summary": "Análise e modelo para prever quais clientes param de usar o app, com os resultados num dashboard.",
        "badge": None,
        "repo": "churn_crm_analise",
        "demo": None,
        "stack": ["Python", "SQL", "Scikit-learn", "Plotly", "Streamlit", "Sweetviz"],
        "problema": (
            "Por que os clientes param de usar um app de delivery? Usei dados de compras e de cadastro para "
            "investigar isso e montar um modelo que estima a chance de cada cliente sair."
        ),
        "solucao": [
            "Consulta e limpeza dos dados em SQL e Python",
            "Análise exploratória com gráficos",
            "Modelo de regressão logística para prever a saída de clientes",
            "Dashboard em Streamlit para navegar pelos resultados",
        ],
        "resultados": [
            "Projeto completo e documentado, da consulta ao dashboard",
            "O tempo sem comprar foi o que mais ajudou a prever a saída",
        ],
        "stats": [],
        "aprendizado": (
            "Medir o peso de cada variável antes de treinar o modelo me poupou de usar dado que não dizia nada sobre o problema."
        ),
        "dados_ficticios": False,
    },
    {
        "slug": "kmeans-fintech",
        "cat": "Machine Learning · Fintech",
        "title": "Perfis de clientes de uma fintech",
        "summary": "Agrupei os clientes de uma fintech por renda e idade e comparei a taxa de pagamento de dívidas de cada grupo.",
        "badge": "Dados anonimizados",
        "repo": "k-means_Fintech",
        "demo": None,
        "stack": ["Python", "K-Means", "Scikit-learn", "Análise Exploratória"],
        "problema": (
            "A ideia era encontrar perfis de clientes de uma fintech pela renda presumida e pela idade, e ver como cada "
            "perfil paga suas dívidas. Isso serve para orientar as decisões de cobrança e retenção."
        ),
        "solucao": [
            "Limpeza e padronização dos dados",
            "Agrupamento dos clientes em 3 perfis com K-Means",
            "Descrição de cada perfil por renda, idade e taxa de pagamento",
        ],
        "resultados": [
            "3 perfis de cliente bem separados por renda e idade",
            "Recomendações para cada perfil, com foco em melhorar a taxa de pagamento",
        ],
        "stats": [],
        "aprendizado": (
            "Escolher o número de grupos foi a parte delicada. Com grupos demais fica difícil interpretar, e com poucos os perfis diferentes se misturam."
        ),
        "dados_ficticios": False,
        "note_lgpd": "Dados anonimizados, inclusive o nome da empresa, seguindo diretrizes de LGPD.",
    },
    {
        "slug": "perfil-clientes",
        "cat": "Analytics · Investimentos",
        "title": "Estudo do perfil dos clientes",
        "summary": "Um banco selecionou clientes para uma campanha de venda de investimento. Analisei quem eram essas pessoas.",
        "badge": None,
        "repo": "Estudo-do-Perfil-dos-Clientes",
        "demo": None,
        "stack": ["Excel", "Estatística descritiva"],
        "problema": (
            "O banco ia oferecer um produto de investimento a um grupo de clientes já escolhido e precisava conhecer esse "
            "grupo antes. Olhei idade, profissão, estado civil, formação, situação de crédito e uso de hipoteca ou empréstimo."
        ),
        "solucao": [
            "Análise exploratória de idade, profissão, estado civil e formação dos clientes selecionados",
            "Cruzamento com situação de crédito (hipoteca, empréstimo, inadimplência) e saldo em conta corrente",
            "Contagem de quantas ligações foram necessárias até cada cliente responder",
        ],
        "resultados": [
            "76% dos clientes trabalham como administrador, operário, técnico ou em serviços gerais",
            "56% são casados, e 62% têm até o ensino médio",
            "84% têm até R$ 3.000 disponíveis em conta corrente, e só 2% têm mais de R$ 10.000",
            "99% dos clientes selecionados não são devedores",
            "82% responderam sobre a compra do título em 1 a 3 ligações",
        ],
        "stats": [
            {"num": "76%", "lbl": "em cargos administrativos/operacionais"},
            {"num": "56%", "lbl": "são casados"},
            {"num": "84%", "lbl": "até R$3.000 em conta corrente"},
            {"num": "99%", "lbl": "não são devedores"},
        ],
        "aprendizado": (
            "A maioria dos selecionados tinha pouco saldo para investir. Antes de mexer na abordagem de venda, "
            "eu perguntaria ao banco como esse grupo foi escolhido."
        ),
        "dados_ficticios": False,
    },
    {
        "slug": "qualidade-central-atendimento",
        "cat": "People Analytics · Machine Learning",
        "title": "Qualidade na central de atendimento",
        "summary": "Modelo em CatBoost para descobrir o que os agentes de contact center com bom desempenho têm em comum.",
        "badge": None,
        "repo": "Qualidade-na-Central-de-Atendimento",
        "demo": None,
        "stack": ["Python", "CatBoost", "Scikit-learn", "Shap", "Statsmodels"],
        "problema": (
            "Uma empresa de contact center aplicava um questionário no Survey Monkey durante o processo seletivo. Ela queria "
            "saber quais respostas estavam mais associadas a bom desempenho seis meses depois, para melhorar o "
            "recrutamento e o treinamento."
        ),
        "solucao": [
            "Tratamento dos dados do questionário de contratação",
            "Modelo em CatBoost para prever o desempenho",
            "Análise do que mais pesou em cada previsão, com Shap",
        ],
        "resultados": [
            "ROC AUC de 72,78% e F1 Score de 73,26%",
            "Disponibilidade para trabalho remoto e experiência prévia com vendas ficaram entre as variáveis mais associadas a bom desempenho",
            "Recomendações de ajuste no recrutamento e no treinamento",
        ],
        "stats": [
            {"num": "72,78%", "lbl": "ROC AUC"},
            {"num": "73,26%", "lbl": "F1 Score"},
        ],
        "aprendizado": (
            "O RH ia querer saber por que cada variável pesava na contratação, e só a previsão não respondia isso. "
            "Com o Shap eu consegui explicar."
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
        "desc": "Desenvolvido com a base pública da Olist. Juntei as bases, tratei os dados em Python e Power Query e criei as medidas em DAX.",
    },
    {
        "img": "analise-campanha.jpg",
        "title": "Análise de Campanha",
        "desc": "Painel no Looker Studio para acompanhar campanhas de marketing ao longo do tempo, com filtro por campanha e período.",
    },
    {
        "img": "eleicoes-2020.jpg",
        "title": "Eleições 2020 no Piemonte Norte da Bahia",
        "desc": "Votos para prefeito e vereador em 9 cidades da região, por zona urbana ou rural e por local de votação.",
    },
    {
        "img": "people-analytics.jpg",
        "title": "People Analytics",
        "desc": "Número de funcionários, contratações, demissões, turnover e salário médio num painel só.",
    },
    {"img": "dashboard-vendas.jpg", "title": "Dashboard de Vendas"},
    {
        "img": "financas-saude.jpg",
        "title": "Finanças e Saúde",
        "desc": "Gestão financeira e operacional de atendimentos de fonoaudiologia. Os dados foram anonimizados para proteger os pacientes.",
    },
    {"img": "dashboard-logistica-1.jpg", "title": "Dashboard de Logística"},
    {"img": "dashboard-logistica-2.jpg", "title": "Dashboard de Logística"},
    {
        "img": "turnover.jpg",
        "title": "Turnover",
        "desc": "Análise exploratória de dados de RH para entender e reduzir a saída de funcionários numa empresa de tecnologia.",
    },
]

EXPERIENCE = [
    {
        "date": "Fev/2026 – Atual",
        "role": "Consultor de Dados e IA Aplicada (Independente)",
        "co": "Data Verso",
        "desc": "Atendo uma consultoria de gestão pública. Desenvolvi um assistente com IA que cobre 50 municípios, o sistema de contratos, a integração com o WhatsApp oficial e o cálculo das receitas da educação.",
    },
    {
        "date": "Set/2024 – Fev/2026",
        "role": "Analista de Dados / Implementation Specialist",
        "co": "Simetrik",
        "desc": "Fui o ponto focal de uma plataforma global de produtos digitais na contabilização automática do extrato bancário, com lançamentos em JSON para o SAP. Também trabalhei com conciliação de cartão, Pix e boleto para delivery e varejo.",
    },
    {
        "date": "Set/2023 – Set/2024",
        "role": "Analista de Dados (Freelancer)",
        "co": "Data Verso",
        "desc": "Desenvolvi consultas SQL em BigQuery e dashboards em Power BI para clientes que não tinham time de dados estruturado.",
    },
    {
        "date": "Abr/2021 – Mai/2023",
        "role": "Senior People Analytics",
        "co": "INTERA Talent Hacking",
        "desc": "Trabalhei na recuperação de contas críticas, analisei métricas de funil de recrutamento e montei dashboards para a liderança.",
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
<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg">
<link rel="stylesheet" href="{prefix}css/style.css">
</head>
<body>
<canvas id="agua" aria-hidden="true"></canvas>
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
    <a href="{home}" class="nav-logo"><img class="nav-logo-img" src="{prefix}assets/vg-simbolo.svg" alt="" width="46" height="44"><img class="nav-logo-nome" src="{prefix}assets/vg-nome.svg" alt="Vinícius Guirra" width="146" height="17"></a>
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
    <img class="footer-logo" src="{"../" if depth else ""}assets/vg-logo.svg" alt="Vinícius Guirra, Inteligência Aplicada" width="230" height="180" loading="lazy">
    <p>&copy; 2026 Vinícius Guirra Oliveira &middot; Desenvolvido em Senhor do Bonfim, Bahia.</p>
  </div>
</footer>
<script src="{"../" if depth else ""}js/main.js"></script>
<script src="{"../" if depth else ""}js/agua.js"></script>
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
        "Vinícius Guirra · Dados e IA aplicada",
        "Portfólio de Vinícius Guirra, que trabalha com dados, IA aplicada, conciliação financeira e BI.",
    )
    html += nav()
    html += f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="reveal in">
      <span class="eyebrow">Dados · BI · IA aplicada</span>
      <h1>Desenvolvo <span class="accent">sistemas de dados e IA</span>.</h1>
      <p class="hero-desc">
        Hoje atendo uma consultoria de gestão pública. Para ela desenvolvi um assistente com IA que
        cita a fonte, um sistema de contratos e o cálculo das receitas da educação.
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
      <h3>Dados, BI e IA aplicada</h3>
      <p>Já trabalhei com conciliação financeira e BI. Hoje desenvolvo sistemas com IA.</p>
      <div class="tag-row">
        {tag_list(["Claude / API Anthropic", "React + TypeScript", "Supabase", "Python", "SQL", "Power BI", "n8n"])}
      </div>
    </div>
  </div>
</section>

<section id="sobre">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Sobre mim</span>
      <h2>Como cheguei aqui.</h2>
    </div>
    <div class="about-body reveal">
      <p>
        Sou formado em <strong>Ciências Econômicas</strong> e aprendi dados trabalhando, com conciliação
        bancária, indicadores de recrutamento e dashboards para times que não tinham estrutura de dados.
        Na <strong>Simetrik</strong>, trabalhei com conciliação financeira para clientes de
        produtos digitais, delivery e varejo.
      </p>
      <p>
        Hoje meu cliente é uma <strong>consultoria de gestão pública</strong> que atende dezenas de municípios.
        A equipe usa o assistente que desenvolvi para responder prefeitos. O Claude lê só os documentos do
        município em questão e cita a fonte. Também desenvolvi o sistema de contratos que substituiu uma planilha de
        47 abas, coloquei no ar o WhatsApp oficial da empresa e programei o cálculo das receitas da educação.
      </p>
    </div>
  </div>
</section>

<section id="projetos">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Projetos em destaque</span>
      <h2>Alguns projetos que desenvolvi.</h2>
      <p>Cada um tem uma página com o contexto e os resultados.</p>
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
      <h2>Painéis que desenvolvi.</h2>
      <p>São de projetos e estudos de caso em e-commerce, logística, RH e saúde.</p>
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
      <h2>Onde trabalhei.</h2>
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
        <p>PDF com a experiência detalhada, a formação e as ferramentas que uso.</p>
      </div>
      <a href="assets/curriculo-vinicius-guirra.pdf" class="btn btn-primary" download>Baixar currículo &darr;</a>
    </div>
  </div>
</section>

<section id="contato">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Contato</span>
      <h2>Me chame no WhatsApp ou mande um e-mail.</h2>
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
        <div class="value">Ver perfil &rarr;</div>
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
        disclaimer = '<div class="disclaimer">Dados fictícios, gerados só para estudo. Nenhum dado real foi usado.</div>'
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
        side_repo = f'<p class="no-repo-note">{p.get("no_repo_reason", "Este projeto não tem repositório público.")}</p>'

    stats_html = ""
    if p["stats"]:
        boxes = "".join(f'<div class="stat-box"><div class="num">{s["num"]}</div><div class="lbl">{s["lbl"]}</div></div>' for s in p["stats"])
        stats_html = f'<div class="stat-grid">{boxes}</div>'

    solucao_html = "".join(f"<li>{s}</li>" for s in p["solucao"])
    solucao_block = ""
    if p.get("mostrar_solucao", True):
        solucao_block = f"""<div class="detail-block reveal">
        <h2>O que foi desenvolvido</h2>
        <ul>{solucao_html}</ul>
      </div>"""
    flow_block = ""
    if p.get("fluxo"):
        steps = "".join(f'<li><span class="flow-n">{i:02d}</span>{t}</li>' for i, t in enumerate(p["fluxo"], 1))
        flow_block = f"""<div class="detail-block reveal">
        <h2>Como funciona</h2>
        <ol class="flow">{steps}</ol>
      </div>"""
    resultados_html = "".join(f"<li>{r}</li>" for r in p["resultados"]) if p["resultados"] else ""

    resultados_block = ""
    if resultados_html:
        resultados_block = f"""<div class="detail-block reveal">
        <h2>Resultados</h2>
        <ul>{resultados_html}</ul>
        {stats_html}
      </div>"""

    html = head(f"{p['title']} · Vinícius Guirra", p["summary"], depth=1)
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
      {flow_block}
      {solucao_block}
      {resultados_block}
      <div class="callout reveal">
        <div class="callout-label">O que aprendi</div>
        <p>{p["aprendizado"]}</p>
      </div>
    </div>
    <aside class="detail-side reveal">
      <h3>Ferramentas</h3>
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
    html = head("Página não encontrada · Vinícius Guirra", "Página não encontrada.")
    html += nav()
    html += """
<section style="padding:140px 0; text-align:center;">
  <div class="wrap reveal in">
    <h1>404</h1>
    <p class="hero-desc" style="margin:20px auto;">Essa página não existe ou mudou de endereço.</p>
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
