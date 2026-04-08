FROM python:3.11-slim

# Instala dependências do sistema necessárias para o oracledb (libaio)
RUN apt-get update && apt-get install -y \
    libaio1t64 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copia requisitos e instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código
COPY . .

# Comando padrão para manter o container rodando ou iniciar a CLI
CMD ["python", "main.py"]
