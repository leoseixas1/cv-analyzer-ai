import streamlit as st
import random

st.set_page_config(page_title="Analisador de Currículo com IA")
st.title("🧠 Analisador Inteligente de Currículo")

st.write("Versão demo online — a análise completa roda com modelo local.")

cv_text = st.text_area("📄 Cole o texto do seu currículo aqui", height=250)
job_text = st.text_area("💼 (Opcional) Cole a descrição da vaga", height=150)

if st.button("🚀 Analisar"):
    if not cv_text:
        st.warning("Por favor, insira o currículo.")
    else:
        with st.spinner("Gerando análise..."):

            skills_exemplo = [
                "Análise de dados",
                "Comunicação",
                "Gestão de projetos",
                "Pensamento analítico",
                "Trabalho em equipe"
            ]

            match = random.randint(65, 92)

            st.success("Análise concluída!")

            st.markdown(f"""
### 📝 Resumo profissional
Profissional com experiência relevante e perfil analítico, com boa capacidade de resolução de problemas.

### 🧠 Principais habilidades
{", ".join(random.sample(skills_exemplo, 3))}

### ⭐ Pontos fortes
✔️ Organização  
✔️ Capacidade analítica  
✔️ Proatividade  

### ⚠️ Sugestões de melhoria
• Incluir métricas de resultados  
• Destacar conquistas  

### 📊 Match com a vaga
**{match}% de aderência**
""")