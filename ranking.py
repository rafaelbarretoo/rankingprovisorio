import streamlit as st
import pandas as pd
import os
import plotly.express as px
from PIL import Image

# Configuração da página com layout mais amplo
st.set_page_config(
    page_title="📈 Ranking Comparativo de Projetos", 
    page_icon="📊",
    layout="wide"
)

# ESTILOS E CSS CUSTOMIZADO
st.markdown("""
    <style>
        /* Estilos gerais */
        .stApp {
            background-color: #f8f9fa;
            font-family: 'Arial', sans-serif;
        }
        
        /* Cabeçalhos */
        .main-header {
            color: #4B0082;
            text-align: center;
            padding: 1rem;
            border-bottom: 2px solid #4B0082;
            margin-bottom: 2rem;
        }
        
        /* Cards */
        .custom-card {
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            background: white;
            border-left: 4px solid #011B70;
        }
        
        /* Dataframes */
        .stDataFrame {
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        /* Títulos */
        .section-title {
            color: #4B0082;
            margin-top: 2rem;
            margin-bottom: 1rem;
            font-weight: 600;
        }
        
        /* Rodapé */
        .footer {
            text-align: center;
            color: #6c757d;
            font-size: 0.9rem;
            margin-top: 2rem;
            padding-top: 1rem;
            border-top: 1px solid #dee2e6;
        }
        
        /* Gráficos */
        .plotly-container {
            border-radius: 8px;
            background: white;
            padding: 1rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)

# CABEÇALHO (opcional - remova se não tiver a imagem)
image = Image.open('headerRank.png')
st.image(image, use_column_width=True)

# TÍTULO PRINCIPAL
st.markdown("""
    <div class="main-header">
        <h1 style='margin:0;'>📊 Ranking Comparativo de Projetos</h1>
        <p style='margin:0; font-size:1.1rem;'>Análise por Médias de Avaliação</p>
    </div>
""", unsafe_allow_html=True)

# Função para carregar e processar os dados
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("Ranking Projetos.xlsx")
        
        # Verificar se as colunas necessárias existem
        required_columns = ['Projeto', 'Média Final', 'Média Problema', 'Média Solução']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            st.error(f"Colunas faltando no arquivo: {', '.join(missing_columns)}")
            return None
        
        return df
    
    except Exception as e:
        st.error(f"Erro ao carregar o arquivo: {e}")
        return None

# Carregar os dados
df = load_data()

if df is not None:
    # Paleta de cores personalizada
    color_palette = ["#4B0082", "#011B70", "#5E35B1", "#3949AB"]
    
    # Container principal
    with st.container():
        st.markdown("""
            <div class="custom-card">
                <h2 style='color: #4B0082; text-align: center;'>📈 Visão Geral dos Projetos</h2>
            </div>
        """, unsafe_allow_html=True)
        
        # Mostrar dataframe original
        st.markdown("**Dados Carregados**")
        st.dataframe(df, use_container_width=True)
        
        # Rankings para cada métrica
        metrics = {
            'Média Final': '🏆 Média Final',
            'Média Problema': '❓ Média Problema',
            'Média Solução': '💡 Média Solução'
        }
        
        for metric, title in metrics.items():
            # Container para cada métrica
            with st.container():
                st.markdown(f"""
                    <div class="custom-card">
                        <h2 style='color: #4B0082; text-align: center;'>{title}</h2>
                    </div>
                """, unsafe_allow_html=True)
                
                # Criar ranking ordenado
                ranking_df = df[['Projeto', metric]].sort_values(by=metric, ascending=False)
                ranking_df = ranking_df.reset_index(drop=True)
                ranking_df.index = ranking_df.index + 1
                ranking_df.index.name = "Posição"
                
                # Layout em colunas
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    st.markdown(f"**Ranking - {metric}**")
                    st.dataframe(
                        ranking_df.style.format({metric: "{:.2f}"}),
                        height=min(400, 50 + len(ranking_df) * 35),
                        use_container_width=True
                    )
                
                with col2:
                    st.markdown(f"**Gráfico Comparativo - {metric}**")
                    
                    # Gráfico de barras
                    fig = px.bar(
                        ranking_df,
                        x='Projeto',
                        y=metric,
                        text=metric,
                        color='Projeto',
                        color_discrete_sequence=color_palette,
                        template='plotly_white',
                        title=f'Comparativo de {metric} entre Projetos'
                    )
                    
                    # Personalizar o gráfico
                    fig.update_traces(
                        texttemplate='%{text:.2f}',
                        textposition='outside',
                        marker_line_color='rgb(8,48,107)',
                        marker_line_width=1.5,
                        opacity=0.9
                    )
                    
                    fig.update_layout(
                        yaxis_range=[0, ranking_df[metric].max() * 1.2],
                        showlegend=False,
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)',
                        xaxis_title="Projeto",
                        yaxis_title=metric,
                        font=dict(size=12)
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                
                # Adicionar linha divisória entre métricas
                st.markdown("---")

# RODAPÉ
st.markdown("""
    <div class="footer">
        Sistema de Análise de Projetos | Desenvolvido com Streamlit
    </div>
""", unsafe_allow_html=True)