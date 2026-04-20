import requests
import os

class AgroAPI:
    def __init__(self):
        self.weather_url = "https://api.open-meteo.com/v1/forecast"
        self.geo_url = "https://nominatim.openstreetmap.org/search"
        self.headers = {
            'User-Agent': 'CaneGuard/1.0 (FIAP Project)'
        }

    def get_weather(self, lat: float, lon: float) -> dict:
        """
        Busca dados climáticos reais usando a API Open-Meteo.
        """
        try:
            params = {
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,weather_code",
                "timezone": "auto"
            }
            response = requests.get(self.weather_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()["current"]
            
            wmo_code = data["weather_code"]
            description = self._map_wmo_code(wmo_code)
            humidity = data["relative_humidity_2m"]
            
            return {
                "temp": data["temperature_2m"],
                "humidity": humidity,
                "description": description,
                "risk_factor": 1.2 if humidity > 80 else 1.0
            }
        except Exception as e:
            print(f"Erro ao acessar API de clima: {e}")
            return {"temp": 0, "humidity": 0, "description": "indisponível", "risk_factor": 1.0}

    def get_coordinates(self, query: str) -> dict:
        """
        Busca coordenadas (lat/lon) a partir de um CEP ou nome de cidade.
        """
        try:
            params = {
                "q": query,
                "format": "json",
                "limit": 1,
                "addressdetails": 1
            }
            response = requests.get(self.geo_url, params=params, headers=self.headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if not data:
                return None
            
            res = data[0]
            return {
                "lat": float(res["lat"]),
                "lon": float(res["lon"]),
                "display_name": res["display_name"]
            }
        except Exception as e:
            print(f"Erro na geocodificação: {e}")
            return None

    def _map_wmo_code(self, code: int) -> str:
        """Mapeia códigos WMO para descrições amigáveis em PT-BR."""
        mapping = {
            0: "Céu limpo",
            1: "Principalmente limpo", 2: "Parcialmente nublado", 3: "Encoberto",
            45: "Nevoeiro", 48: "Nevoeiro com geada",
            51: "Drizzle leve", 53: "Drizzle moderado", 55: "Drizzle denso",
            61: "Chuva leve", 63: "Chuva moderada", 65: "Chuva forte",
            80: "Pancadas de chuva leves", 81: "Pancadas de chuva moderadas", 82: "Pancadas de chuva violentas",
            95: "Trovoada", 96: "Trovoada com granizo leve", 99: "Trovoada com granizo forte"
        }
        return mapping.get(code, f"Desconhecido ({code})")

    def fetch_market_data(self) -> dict:
        """Simula a busca de preços de mercado."""
        return {
            "preco_atr": 1.25,
            "moeda": "BRL"
        }

