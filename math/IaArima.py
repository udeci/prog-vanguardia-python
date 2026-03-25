import pandas as pd
import numpy as np
from datetime import date, timedelta
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller

NUM_PERIODS = 100
np.random.seed(42)
START_DATE = date.today() + timedelta(days=1)

# --- 1. Creación del DataFrame de Reservas ---
fechas = pd.date_range(start=START_DATE, periods=NUM_PERIODS)
reservas = np.random.randint(50, 150, size=NUM_PERIODS)
stock_inicial = np.random.randint(200, 500, size=NUM_PERIODS)
recepciones = np.random.randint(0, 100, size=NUM_PERIODS)

df_historico = pd.DataFrame({
    'Fecha': fechas,
    'Reservas': reservas,
    'Stock_Inicial': stock_inicial,
    'Recepciones': recepciones
})

df_historico['Stock_Final'] = df_historico['Stock_Inicial'] - df_historico['Reservas'] + df_historico['Recepciones']
df_historico['Stock_Inicial_Dia_Sig'] = df_historico['Stock_Final'].shift(1)
df_historico.loc[0, 'Stock_Inicial_Dia_Sig'] = df_historico.loc[0, 'Stock_Inicial']
df_historico = df_historico.drop(columns=['Stock_Inicial']).rename(columns={'Stock_Inicial_Dia_Sig': 'Stock_Inicial'})
df_historico['Fecha'] = pd.to_datetime(df_historico['Fecha'])
df_historico = df_historico.set_index('Fecha')

# --- 2. DEFINICIÓN DE reservas_serie ---
reservas_serie = df_historico['Reservas'].astype(float)
reservas_serie = reservas_serie.asfreq('D')

# --- 3. Prueba de Estacionariedad (ADF) ---
d = 0
try:
    resultado_adf = adfuller(reservas_serie.dropna())
    p_value = resultado_adf[1]
    if p_value > 0.05:
        d = 1
    else:
        d = 0
    print(f"Valor p de la Prueba ADF (Reservas): {p_value:.4f}")
    print(f"Orden de Diferenciación (d) determinado: {d}")
except Exception as e:
    print(f"Error al ejecutar la prueba ADF: {e}. Usando d=0 por defecto.")
    d = 0

# --- 4. Definición y Entrenamiento del Modelo ARIMA ---
orden_arima = (5, d, 0)
print("\n--- Modelo ARIMA y Predicción de Reservas ---")
print(f"Usando orden ARIMA: {orden_arima}")

try:
    modelo_arima = ARIMA(reservas_serie, order=orden_arima)
    resultado_arima = modelo_arima.fit()
    print("Modelo ARIMA entrenado con éxito.")

    # --- 5. Realizar la Predicción ---
    pasos_prediccion = 7
    prediccion_arima = resultado_arima.get_forecast(steps=pasos_prediccion)
    reservas_predichas_arima = prediccion_arima.predicted_mean
    conf_int = prediccion_arima.conf_int()

    stock_inicial_proximo_arima = df_historico['Stock_Final'].iloc[-1]
    recepciones_esperadas_proximo_arima = 50

    stock_final_predicho_arima = stock_inicial_proximo_arima - reservas_predichas_arima.iloc[0] + recepciones_esperadas_proximo_arima

    print(f"\nReservas predichas para el día 1: {reservas_predichas_arima.iloc[0]:.2f}")
    print(f"Stock Final Predicho (Día 1) con ARIMA: {stock_final_predicho_arima:.0f}")

except Exception as e:
    print(f"Error al entrenar/predecir con ARIMA: {e}")
    print("El modelo ARIMA puede ser sensible a los datos sintéticos.")

# --- 6. Graficar la Predicción ---
if 'prediccion_arima' in locals():
    indice_futuro = pd.date_range(start=reservas_serie.index[-1] + pd.Timedelta(days=1), periods=pasos_prediccion)
    reservas_predichas_arima.index = indice_futuro
    conf_int.index = indice_futuro

    plt.figure(figsize=(14, 6))
    plt.plot(reservas_serie, label='Reservas Históricas')
    plt.plot(reservas_predichas_arima, label='Predicción ARIMA', color='red')
    plt.fill_between(conf_int.index, conf_int.iloc[:, 0], conf_int.iloc[:, 1], color='pink', alpha=0.3,
                     label='Intervalo de Confianza (95%)')
    plt.title('Predicción de Reservas con Modelo ARIMA')
    plt.xlabel('Fecha')
    plt.ylabel('Reservas')
    plt.legend()
    plt.grid(True)
    plt.show()

    print("\nAquí tienes el gráfico de la predicción de reservas a futuro:")