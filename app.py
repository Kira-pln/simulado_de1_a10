import streamlit as st

st.set_page_config(
    page_title="Simulado Concurso AEE",
    layout="wide"
)

# ==========================================
# QUESTÕES
# ==========================================

questoes = [

{
    "pergunta": """**Questão 01**

As políticas contemporâneas de acessibilidade comunicacional representam uma complexa interface entre a garantia de direitos fundamentais, a ressignificação de conceitos pedagógicos tradicionais e a reconfiguração dos espaços escolares como ambientes democraticamente inclusivos. Nesse contexto, a implementação de sistemas de comunicação aumentativa e alternativa em instituições escolares pressupõe uma compreensão multidimensional que ultrapassa a dimensão técnica ou assistencial.

Analise as seguintes afirmativas sobre os fundamentos que subjazem às políticas de acessibilidade comunicacional:

I. A sustentabilidade de políticas de acessibilidade comunicacional em instituições escolares repousa fundamentalmente na consolidação de mudanças nas estruturas organizacionais e na alocação orçamentária contínua, sendo as transformações nas concepções pedagógicas e nas atitudes dos profissionais de educação consequências naturais que emergem automaticamente da disponibilização de recursos materiais adequados e de ambientes fisicamente acessíveis.

II. Os sistemas de comunicação aumentativa e alternativa, quando implementados como estratégia integrada aos processos pedagógicos comuns e não como apêndice segregado, contribuem para a desconstrução de hierarquias cognitivas historicamente estabelecidas, permitindo que a escola reconheça múltiplas formas de expressão e compreensão como legítimas manifestações de pensamento e participação social.

III. A capacitação de profissionais de educação para atender pessoas com necessidades complexas de comunicação constitui responsabilidade compartilhada entre a administração pública e as instituições escolares, implicando não apenas em transmissão de procedimentos técnicos, mas também em reflexão crítica sobre concepções subjacentes de normalidade, deficiência e cidadania.

É correto o que se afirma em:""",
    "opcoes": [
        "II e III, apenas.",
        "I e III, apenas.",
        "I, II e III.",
        "II, apenas.",
        "I, apenas."
    ],
    "resposta": 0
},

{
    "pergunta": """**Questão 02**

A relação entre leitura, tecnologia e formação cidadã constitui uma das preocupações centrais da educação contemporânea no Brasil. Estudos recentes indicam transformações significativas nos hábitos de leitura e na compreensão de textos, fenômeno que demanda reflexão crítica sobre as práticas pedagógicas e as políticas educacionais.

Nesse contexto, considerando a complexidade das dinâmicas entre leitura, tecnologia digital e desenvolvimento de competências para a cidadania plena, analise as seguintes afirmativas:

I. A deterioração dos hábitos de leitura entre os brasileiros está correlacionada a fatores de pobreza de tempo percebido e excesso de estímulos visuais de baixa complexidade em redes sociais. Uma resposta pedagógica efetiva seria intensificar programas de obrigatoriedade de leitura em sala de aula, estabelecendo controles avaliativos rigorosos sobre compreensão textual, pois a compulsão regulada pelo sistema escolar compensaria a falta de incentivo familiar e a ausência de hábito doméstico de leitura.

II. A formação de leitores proficientes depende de múltiplas dimensões que incluem a disponibilidade de espaços de acesso (como bibliotecas bem estruturadas), a transformação de concepções sobre leitura como experiência viva e emocional, e a mediação crítica dos professores que influenciam significativamente esse processo.

III. A integração responsável de plataformas interativas, jogos narrativos e recursos digitais às metodologias de ensino pode ampliar as possibilidades de compreensão textual e despertar interesse pela leitura, particularmente entre jovens imersos em ambientes de múltiplos estímulos e comunicação instantânea.

É correto o que se afirma em:""",
    "opcoes": [
        "I, apenas.",
        "II e III, apenas.",
        "I, II e III.",
        "II, apenas.",
        "I e III, apenas."
    ],
    "resposta": 1
},

{
    "pergunta": """**Questão 03**

O Sistema Nacional de Educação (SNE), sancionado em 2025 e regulamentado pela Lei Complementar n.º 220, institui mecanismos de articulação entre os entes federados para implementação integrada de políticas educacionais.

Nesse contexto, a Lei prevê a criação de instâncias formais de diálogo e negociação entre União, Estados, Distrito Federal e Municípios. A Comissão Intergestores Tripartite da Educação (Cite) e a Comissão Intergestores Bipartite da Educação (Cibe) funcionam como espaços estratégicos para pactuação de responsabilidades e prioridades.

Ao encontro disso, considerando os objetivos do SNE e sua estrutura de governança colaborativa, as funções dessas comissões intergestoras articulam-se de modo a:""",
    "opcoes": [
        "Articular iniciativas de integração entre entes federados e, ao mesmo tempo, facilitar que cada secretaria estadual e municipal mantenha autonomia administrativa completa na implementação de políticas.",
        "Deliberar sobre os currículos e conteúdos específicos a serem ensinados em todas as escolas do Brasil.",
        "Coordenar políticas educacionais através de comissões que definem marcos legais mínimos, mas transferem ao Ministério da Educação a decisão final.",
        "Estabelecer espaços formais de diálogo, nos quais diferentes níveis de governo negociam responsabilidades, definem padrões mínimos de qualidade e promovem continuidade das políticas educacionais.",
        "Implementar um modelo de pactuação apenas consultivo, sem poder vinculante."
    ],
    "resposta": 3
},

{
    "pergunta": """**Questão 04**

A Lei n.º 15.240, de 2025, alterou o Estatuto da Criança e do Adolescente (ECA) ao reconhecer oficialmente o abandono afetivo como ato ilícito civil.

Nesse contexto, a incorporação do abandono afetivo como ato ilícito civil no ordenamento jurídico brasileiro relaciona-se aos seguintes fundamentos educacionais:""",
    "opcoes": [
        "Hierarquização de direitos.",
        "Responsabilidade exclusivamente penal.",
        "Centralização da escola em todas as funções de cuidado emocional.",
        "Separação absoluta entre responsabilidades familiares e escolares.",
        "Integração de cuidado emocional e convivência familiar como dimensões inseparáveis do desenvolvimento integral."
    ],
    "resposta": 4
},

{
    "pergunta": """**Questão 05**

A Lei n.º 15.231, de 2025, alterou a Lei de Diretrizes e Bases da Educação Nacional e a Política Nacional de Prevenção da Automutilação e do Suicídio.

Essa responsabilidade das escolas de comunicar situações de risco relaciona-se diretamente a princípios educacionais de:""",
    "opcoes": [
        "Criminalização de comportamentos de automutilação.",
        "Padronização nacional uniforme sem considerar contextos locais.",
        "Transferência exclusiva para conselhos tutelares.",
        "Proteção integral da criança e adolescente mediante ação integrada entre instituições educacionais e órgãos de defesa de direitos.",
        "Imposição de vigilância constante sem diálogo com famílias."
    ],
    "resposta": 3
},

{
    "pergunta": """**Questão 06**

O Programa Nacional de Direitos Humanos (PNDH-3) estabelece que educação em direitos humanos é mecanismo de fortalecimento da democracia.

A função da educação em direitos humanos nas escolas fundamenta-se em:""",
    "opcoes": [
        "Articulação paralela entre segurança e educação.",
        "Campanhas pontuais sem integração curricular.",
        "Reconhecimento da dignidade como condição para aprendizagem e combate às discriminações estruturais.",
        "Tratamento opcional dos direitos humanos.",
        "Priorização exclusiva de demandas urbanas."
    ],
    "resposta": 2
},

{
    "pergunta": """**Questão 07**

A Política Nacional de Educação Digital (PNED), instituída pela Lei n.º 14.533/2023, busca garantir inserção da educação digital em todos os níveis e modalidades.

A articulação entre PNED e práticas pedagógicas progressistas deve reconhecer que:""",
    "opcoes": [
        "Educação digital deve priorizar hardware.",
        "Letramento digital sozinho é suficiente.",
        "Formação integral independe de políticas inclusivas.",
        "Domínio técnico é o principal objetivo.",
        "Letramento digital deve articular-se com reflexão crítica e consciência cidadã."
    ],
    "resposta": 4
},

{
    "pergunta": """**Questão 08**

Leia o excerto:

"Entre input e resultado, há um mundo..."

A avaliação de políticas e programas educacionais deve reconhecer que:""",
    "opcoes": [
        "Implementação é permanente e complexa, interagindo múltiplos fatores sociais.",
        "Pesquisa deve estabelecer padrões ideais fixos.",
        "Protocolos padronizados capturam toda diversidade escolar.",
        "Programas podem ser avaliados isoladamente.",
        "A implementação segue ciclos rígidos."
    ],
    "resposta": 0
},

{
    "pergunta": """**Questão 09**

Um estudo recente do Todos Pela Educação analisou dados de investimento por aluno em redes municipais brasileiras entre 2017 e 2023.

A perspectiva que melhor fundamenta as políticas de financiamento educacional em contextos de desigualdade é:""",
    "opcoes": [
        "Diferenças de desempenho refletem apenas capacidade cognitiva.",
        "Mais investimento sempre garante melhoria proporcional.",
        "Qualidade educacional depende de gestão eficiente articulada com políticas de equidade.",
        "A educação atingiu limite máximo de qualidade.",
        "Fatores socioeconômicos tornam investimentos desnecessários."
    ],
    "resposta": 2
},

{
    "pergunta": """**Questão 10**

Um estudo recente do Cetic.br revelou mudanças significativas nas práticas de acesso à internet por crianças e adolescentes nas escolas brasileiras em 2025.

As estratégias pedagógicas e de gestão escolar que melhor articulam essas dimensões são:""",
    "opcoes": [
        "Reduzir acesso escolar e transferir responsabilidade.",
        "Restrição ao acesso combinada com letramento digital estruturado e inclusão digital.",
        "Eliminar acesso em escolas e ambientes domésticos.",
        "Abandonar tecnologias na escola.",
        "Ampliar acesso irrestrito confiando apenas em filtros."
    ],
    "resposta": 1
}

]

# ==========================================
# ESTADO
# ==========================================

total_questoes = len(questoes)

if "respostas" not in st.session_state:
    st.session_state.respostas = [None] * total_questoes

# ==========================================
# INTERFACE
# ==========================================

st.title("📚 Simulado Concurso AEE")

st.write(f"Total de questões: {total_questoes}")

# ==========================================
# QUESTÕES
# ==========================================

for i, q in enumerate(questoes):

    st.markdown("---")
    st.markdown(q["pergunta"])

    opcoes_formatadas = [
        f"{chr(65+j)}) {op}"
        for j, op in enumerate(q["opcoes"])
    ]

    resposta_usuario = st.radio(
        "Selecione uma alternativa:",
        opcoes_formatadas,
        key=f"questao_{i}"
    )

    if resposta_usuario:
        indice = opcoes_formatadas.index(resposta_usuario)
        st.session_state.respostas[i] = indice

# ==========================================
# RESULTADO
# ==========================================

st.markdown("---")

if st.button("Finalizar Simulado"):

    if None in st.session_state.respostas:
        st.warning("Responda todas as questões antes de finalizar.")
    else:

        acertos = 0
        erros = []

        for i, q in enumerate(questoes):

            resposta_usuario = st.session_state.respostas[i]
            resposta_correta = q["resposta"]

            if resposta_usuario == resposta_correta:
                acertos += 1
            else:
                erros.append({
                    "questao": i + 1,
                    "marcada": chr(65 + resposta_usuario),
                    "correta": chr(65 + resposta_correta),
                    "texto_correto": q["opcoes"][resposta_correta]
                })

        percentual = (acertos / total_questoes) * 100

        st.title("✅ Resultado Final")

        st.success(f"Acertos: {acertos}/{total_questoes}")
        st.info(f"Aproveitamento: {percentual:.1f}%")

        if erros:

            st.error(f"Você errou {len(erros)} questão(ões).")

            st.subheader("📌 Gabarito das questões erradas")

            for erro in erros:

                st.markdown(f"""
### Questão {erro['questao']}

- Sua resposta: **{erro['marcada']}**
- Resposta correta: **{erro['correta']}**

✅ Alternativa correta:
> {erro['texto_correto']}
""")
        else:
            st.balloons()
            st.success("Parabéns! Você acertou todas as questões.")
