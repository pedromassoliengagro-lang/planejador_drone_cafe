import streamlit as st

# --- Configuração da Página ---
st.set_page_config(page_title="Gestão de Pulverização", page_icon="🚁")

st.title("🚁 Planejador de Voo - Aplicação de Defensivos")
st.write("Insira os dados do talhão para calcular a logística de calda e baterias.")

# --- Entrada de Dados (Interface Web) ---
nome_fazenda = st.text_input("Nome da Fazenda:")
area = st.number_input("Tamanho do talhão (Hectares):", min_value=0.0, step=0.5)
dose = st.number_input("Dose do produto (Litros/ha):", min_value=0.0, step=0.1)

if st.button("Calcular Logística"):
    if area > 0 and dose > 0:
        
        # --- Processamento Matemático ---
        total_calda = area * dose
        capacidade_tanque = 15

        voos_completos = total_calda // capacidade_tanque
        calda_restante = total_calda % capacidade_tanque

        total_voos = int(voos_completos)
        if calda_restante > 0:
            total_voos += 1

        # --- Saída de Dados e Interface Visual ---
        st.divider() 
        st.subheader(f"Relatório: {nome_fazenda}")
        
        col1, col2 = st.columns(2)
        col1.metric("Volume Total", f"{total_calda:.2f} L")
        col2.metric("Decolagens Estimadas", total_voos)

        if total_calda > capacidade_tanque:
            st.warning("⚠️ ALERTA LOGÍSTICO: O volume excede o tanque. Programe paradas.")
        else:
            st.success("✅ STATUS VERDE: Aplicação pode ser concluída em voo único.")
            
    else:
        st.error("Por favor, insira valores maiores que zero para área e dose.")
