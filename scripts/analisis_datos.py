import pandas as pd
import matplotlib.pyplot as plt
import os

# Definimos rutas relativas para acceder a los archivos del proyecto
ruta_datos = os.path.join("datos", "sales_sample_2024.csv")
ruta_grafico = os.path.join("resultados", "grafico_resultados.png")

# Cargamos el dataset CSV utilizando pandas
df = pd.read_csv(ruta_datos)
# Convertimos la columna de fechas al formato datetime para facilitar el análisis temporal
df['sales_date'] = pd.to_datetime(df['sales_date'])

# Calculamos la facturación total sumando la columna 'sales_amount'
ventas_totales = df['sales_amount'].sum()
print(f"Ventas Totales: ${ventas_totales:,.2f}")

# Identificamos el registro asociado a la venta de mayor valor
id_operacion_maxima = df.loc[df['sales_amount'].idxmax()]['id']
print(f"ID Mayor Registro de Venta: {id_operacion_maxima}")

# Agrupamos los datos por mes ('M') y sumamos los montos facturados
ventas_mensuales = df.groupby(df['sales_date'].dt.to_period('M'))['sales_amount'].sum()

# Generamos un gráfico de líneas para visualizar la evolución mensual de ventas
plt.figure(figsize=(10, 5))
ventas_mensuales.plot(kind='line', marker='o', color='#1f77b4', linewidth=2)

# ordenamos títulos y cuadrícula para la lectura
plt.title('Evolución Temporal de Ventas Comerciales', fontsize=12, fontweight='bold')
plt.xlabel('Periodo Mensual')
plt.ylabel('Monto Total de Ventas ($)')
plt.grid(True, linestyle='--', alpha=0.5)

# Creamos automáticamente la carpeta de resultados si aún no existe
os.makedirs("resultados", exist_ok=True)

# Exportamos el gráfico generado en formato PNG
plt.savefig(ruta_grafico, bbox_inches='tight')
plt.close()

print("[OK] Script ejecutado y gráfico exportado correctamente en /resultados")
