import streamlit as st
import pandas as pd
import altair as alt

# --- Configuración de la Página ---
st.set_page_config(
    page_title="Dashboard de Comportamiento de Compra",
    page_icon="🛒",
    layout="wide"
)

# --- Carga de Datos ---
@st.cache_data
def load_data(file_path):
    """
    Carga los datos desde un archivo CSV.
    """
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        st.error(f"Error: No se encontró el archivo en la ruta: {file_path}")
        return None
    except Exception as e:
        st.error(f"Error al cargar los datos: {e}")
        return None

# Cargar el dataframe
df = load_data("shopping_behavior_updated.csv")

if df is not None:

    # --- 1. Título Dinámico ---
    st.title("🛒 Dashboard de Comportamiento de Compra")

    # --- 7. Filtro Único (en el Sidebar) ---
    st.sidebar.header("Filtros del Dashboard")
    
    seasons = df['Season'].unique().tolist()
    seasons_with_all = ["All seasons"] + seasons
    
    selected_season = st.sidebar.selectbox(
        "Selecciona una Temporada:",
        options=seasons_with_all
    )

    # --- Lógica de Filtrado ---
    if selected_season == "All seasons":
        df_filtered = df.copy()
    else:
        df_filtered = df[df['Season'] == selected_season]

    # --- 2. Sección de Resumen (Métricas/KPIs) ---
    st.markdown("## Resumen General")

    total_sales = df_filtered['Purchase Amount (USD)'].sum()
    avg_rating = df_filtered['Review Rating'].mean()
    unique_customers = df_filtered['Customer ID'].nunique()

    col_metric1, col_metric2, col_metric3 = st.columns(3)
    col_metric1.metric(
        label="Ventas Totales (USD)",
        value=f"${total_sales:,.0f}"
    )
    col_metric2.metric(
        label="Rating Promedio",
        value=f"{avg_rating:.1f} ⭐"
    )
    col_metric3.metric(
        label="Clientes Únicos",
        value=f"{unique_customers}"
    )

    st.markdown("---") # Separador horizontal

    # --- INICIO DE LA SECCIÓN DE GRÁFICOS (MODIFICADA) ---
    
    st.subheader("Análisis de Ventas por Género")
    
    # --- Fila 1: Gráficos de Género ---
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        # --- 3. Gráfico de Pie: Gender vs Purchase Amount ---
        chart_pie = alt.Chart(df_filtered).mark_arc(outerRadius=120).encode(
            theta=alt.Theta("sum(Purchase Amount (USD))", stack=True), 
            color=alt.Color("Gender"),
            tooltip=["Gender", "sum(Purchase Amount (USD))"]
        ).properties(
            title="Proporción de Ventas por Género"
        )
        st.altair_chart(chart_pie, use_container_width=True)

    with col_chart2:
        # --- 4. Gráfico de Barras Horizontal: Gender, Purchase Amount, Frequency ---
        chart_horizontal_bar = alt.Chart(df_filtered).mark_bar().encode(
            y=alt.Y('Gender'),
            x=alt.X('sum(Purchase Amount (USD))', title="Ventas Totales (USD)"),
            color=alt.Color('Frequency of Purchases'),
            tooltip=['Gender', 'Frequency of Purchases', 'sum(Purchase Amount (USD))']
        ).properties(
            title="Ventas por Género y Frecuencia de Compra"
        ).interactive()
        st.altair_chart(chart_horizontal_bar, use_container_width=True)

    st.markdown("---") # Separador horizontal
    
    st.subheader("Análisis Geográfico y de Artículos")

    # --- Fila 2: Gráficos de Ubicación y Artículos ---
    col_chart3, col_chart4 = st.columns(2)
    
    with col_chart3:
        # --- 5. Gráfico de Barras Vertical: Location vs Purchase Amount ---
        df_location_sales = df_filtered.groupby("Location")['Purchase Amount (USD)'].sum().reset_index()
        df_top10_locations = df_location_sales.nlargest(10, 'Purchase Amount (USD)')

        chart_location = alt.Chart(df_top10_locations).mark_bar().encode(
            x=alt.X("Location", sort='-y'), # Ordenar por el eje Y (ventas)
            y=alt.Y("Purchase Amount (USD)", title="Ventas Totales (USD)"),
            tooltip=["Location", "Purchase Amount (USD)"]
        ).properties(
            title="Top 10 Ventas Totales por Ubicación"
        ).interactive() 
        st.altair_chart(chart_location, use_container_width=True)

    with col_chart4:
        # --- 6. Gráfico de Barras Vertical: Item Purchased vs Avg Review Rating ---
        df_item_rating = df_filtered.groupby("Item Purchased")['Review Rating'].mean().reset_index()

        chart_item_rating = alt.Chart(df_item_rating).mark_bar().encode(
            x=alt.X("Item Purchased", sort='-y', title="Artículo Comprado"),
            y=alt.Y("Review Rating", title="Rating Promedio"),
            tooltip=["Item Purchased", "Review Rating"]
        ).properties(
            title="Rating Promedio por Tipo de Artículo"
        ).interactive()
        st.altair_chart(chart_item_rating, use_container_width=True)

    # --- FIN DE LA SECCIÓN DE GRÁFICOS (MODIFICADA) ---

    st.markdown("---") # Separador horizontal

    # --- 8. Tabla Final Ordenada ---
    st.subheader(f"Todos los Datos ({selected_season})")
    df_sorted = df_filtered.sort_values(by="Review Rating", ascending=False)
    st.dataframe(df_sorted)

else:
    st.warning("No se pudieron cargar los datos. Asegúrate de que el archivo 'shopping_behavior_updated.csv' esté en la misma carpeta.")