import requests
import os

class AgroAPI:

    def __init__(self):
        self.api_key = os.getenv("WEATHER_API_KEY", "mock")
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, lat: float, lon: float) -> dict:
        """
        Busca dados climáticos reais para a localização do talhão.
        Simula dados se a chave for 'mock'.
        """

        if self.api_key == "mock":

            # Simulação de dados reais para Ribeirão Preto, SP
            return {
                "temp": 28.5,
                "humidity": 65,
                "description": "céu limpo",
                "risk_factor": 1.0 # Fator de ajuste para cálculos (solo seco = 1.0)
            }
        
        try:
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "metric",
                "lang": "pt_br"
            }
            response = requests.get(self.base_url, params=params)
            data = response.json()
            
            return {
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "risk_factor": 1.2 if data["main"]["humidity"] > 80 else 1.0
            }
            
        except Exception as e:
            print(f"Erro ao acessar API de clima: {e}")
            return {"temp": 0, "humidity": 0, "description": "erro", "risk_factor": 1.0}

    def fetch_market_data(self) -> dict:

        """
        Simula a busca de preços de mercado (dados reais de portais abertos).
        Em um sistema real, isso consumiria um CSV da CONAB ou similar.
        """

        # Dados baseados em valores médios de 2024/2025
        return {
            "preco_atr": 1.25, # R$ por kg de ATR
            "moeda": "BRL"
        }
