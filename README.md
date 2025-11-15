🛒 Dashboard de Comportamiento de Compra
Este proyecto es un dashboard interactivo construido con Streamlit, Pandas y Altair para analizar y visualizar datos de comportamiento de compra. El dashboard carga un conjunto de datos (shopping_behavior_updated.csv) y presenta varias métricas y gráficos clave.

📊 Características Principales
El dashboard está organizado en varias secciones clave para facilitar el análisis:

1. Filtros Interactivos
Filtro por Temporada: Ubicado en la barra lateral (sidebar), permite al usuario seleccionar una temporada específica ("Winter", "Spring", "Summer", "Fall") o ver todas las temporadas ("All seasons"). Todos los gráficos y métricas del dashboard se actualizan dinámicamente según esta selección.

2. Resumen General (KPIs)
Una sección superior que muestra tres métricas clave (KPIs) calculadas a partir de los datos filtrados:

Ventas Totales (USD): La suma total del Purchase Amount (USD).

Rating Promedio: La media del Review Rating.

Clientes Únicos: El conteo de Customer ID únicos.

3. Visualización de Datos
El dashboard incluye cuatro gráficos principales (creados con Altair) divididos en dos filas:

Fila 1: Análisis de Género

Proporción de Ventas por Género: Un gráfico de pastel (pie chart) que muestra la distribución de las ventas totales entre géneros.

Ventas por Género y Frecuencia de Compra: Un gráfico de barras horizontales apiladas que desglosa las ventas totales por género y Frequency of Purchases.

Fila 2: Análisis Geográfico y de Artículos

Top 10 Ventas Totales por Ubicación: Un gráfico de barras verticales que muestra las 10 ubicaciones (Location) con mayor volumen de ventas.

Rating Promedio por Tipo de Artículo: Un gráfico de barras verticales que compara el rating promedio (Review Rating) para cada Item Purchased.

4. Tabla de Datos Detallada
Todos los Datos: Al final de la página, se muestra un DataFrame de Pandas con todos los datos correspondientes a la temporada seleccionada.

Ordenamiento: La tabla está ordenada por Review Rating de forma descendente, permitiendo identificar rápidamente las transacciones mejor valoradas.

💾 Fuente de Datos
Este dashboard depende de un archivo CSV llamado: shopping_behavior_updated.csv

Asegúrate de que este archivo esté ubicado en el mismo directorio que el script shopping.py para que la aplicación pueda cargarlo correctamente.

🛠️ Requisitos e Instalación
Para ejecutar este proyecto, necesitarás tener Python 3 y las siguientes bibliotecas instaladas:

streamlit

pandas

altair

Puedes instalarlas usando pip:

Bash

pip install streamlit pandas altair
🚀 Cómo Ejecutar la Aplicación
Abre tu terminal o línea de comandos.

Navega hasta el directorio donde se encuentran shopping.py y shopping_behavior_updated.csv.

Ejecuta el siguiente comando:

Bash

streamlit run shopping.py
Streamlit iniciará un servidor local y abrirá automáticamente el dashboard en tu navegador web.