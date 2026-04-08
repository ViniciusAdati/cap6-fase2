# CaneGuard: Otimização da Colheita de Cana-de-Açúcar

## Objetivo e Contexto do Agronegócio
O agronegócio é o motor da economia brasileira, mas enfrenta desafios gigantescos em eficiência. Este projeto, foca na **Cana-de-Açúcar**, especificamente no problema das **perdas na colheita mecanizada**.

Enquanto a colheita manual perde cerca de 5% da produção, a mecanizada pode chegar a **15%**. Em estados como São Paulo, isso representa um prejuízo anual de **R$ 20 milhões**. O **CaneGuard** visa mitigar esse problema através do monitoramento técnico rigoroso, integrando dados de campo, laboratório e clima.

## Inovação e Diferenciais
- **Agrotechnology:** Integração com a API **OpenWeather** para considerar o fator climático (umidade) no cálculo de risco da perda.
- **Precisão Técnica:** Implementação do cálculo de **ATR (Açúcar Total Recuperável)** para determinar a qualidade da cana no momento da colheita.
- **Análise Reativa:** Sistema de classificação de perdas (Aceitável, Alta, Crítica) com exportação automática de relatórios para tomada de decisão imediata.

## 🛠 Requisitos Técnicos Implementados (FIAP)
1.  **Subalgoritmos:** Funções com passagem de parâmetros em `utils/calculos.py` para cálculos de ATR, perdas e formatação.
2.  **Estruturas de Dados:** Uso extensivo de Dicionários (para dados de clima e colheita), Listas (para listagem de talhões) e Tuplas (retorno do banco).
3.  **Arquivos:** 
    - **JSON:** Persistência de configurações de calibração das máquinas colhedoras.
    - **Texto (TXT):** Geração de relatórios de safra formatados para o produtor.
4.  **Banco de Dados:** Conexão com **Oracle Database** via `oracledb` para armazenamento histórico de talhões e monitoramento.
5.  **Docker:** Ecossistema completo preparado para rodar em containers, garantindo portabilidade.

## Como Executar
1.  Certifique-se de ter o **Docker** e **Docker Compose** instalados.
2.  No terminal, dentro da pasta do projeto, execute:
    ```bash
    docker-compose up --build
    ```
3.  O sistema iniciará o banco Oracle e a aplicação Python. Você poderá interagir com o menu via CLI.
4.  Para executar no seu terminal apos a instalação do container, execute:
    ```bash
    docker attach caneguard_app 
    ```
    

---
*Desenvolvido como parte do currículo de Python da FIAP - Capitítulos 3 ao 6.*
