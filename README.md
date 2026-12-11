# CaneGuard: Otimização da Colheita de Cana-de-Açúcar

## Objetivo e Contexto do Agronegócio
O agronegócio é o motor da economia brasileira, focado aqui na **Cana-de-Açúcar** e no desafio das **perdas na colheita mecanizada**. O **CaneGuard** visa mitigar esse problema através do monitoramento técnico rigoroso, integrando dados de campo, laboratório e clima (via API Open-Meteo, com localização pelo Nominatim/OpenStreetMap), com persistência completa em banco de dados Oracle.

## Funcionalidades
- **Talhões:** cadastrar, listar (tabela com Pandas), alterar, excluir um ou todos.
- **Monitoramento de colheita:** calcula a perda na colheita mecanizada a partir do peso dos resíduos na amostra e da produtividade esperada (TCH), em t/ha e em %, e classifica como **ACEITÁVEL** (até 5%), **ALTA** ou **CRÍTICA** (acima de 10%). Também estima o **ATR** (Açúcar Total Recuperável) por uma fórmula didática simplificada.
- **Clima real:** busca o clima atual da localização configurada na API [Open-Meteo](https://open-meteo.com/).
- **Localização:** converte CEP ou cidade em coordenadas com o [Nominatim](https://nominatim.org/) (OpenStreetMap) e salva a configuração.
- **Calibração de máquina:** salva as configurações em JSON.
- **Relatórios:** exporta e lê relatórios de safra em TXT.

## Tecnologias
Python · Oracle Database (`oracledb`) · Pandas · `tabulate` · `requests` · `python-dotenv` · Docker

## Estrutura
```
main.py                   # menus e fluxo do sistema
data/database_manager.py  # conexão e CRUD no Oracle
data/file_handler.py      # arquivos JSON (calibração) e TXT (relatórios)
services/agro_api.py      # Open-Meteo (clima) e Nominatim (geolocalização)
utils/calculos.py         # ATR, perda de colheita e validações
```

## Requisitos Técnicos Implementados (Capítulo 6 - FIAP)
1.  **CRUD Completo:** Gerenciamento total de talhões (Cadastrar, Listar, Alterar, Excluir e Excluir Todos).
2.  **Visualização de Dados:** Uso da biblioteca **Pandas** para exibição de relatórios e listagens em formato tabular.
3.  **Tratamento de Exceções:** Robustez contra falhas de conexão, entradas inválidas e interrupções de usuário (`Ctrl+C`).
4.  **Manipulação de Arquivos:** 
    - **JSON:** Persistência de configurações de calibração.
    - **Texto (TXT):** Geração e visualização de relatórios de safra.
5.  **Banco de Dados:** Conexão dinâmica com **Oracle Database** via `oracledb`.

---

## Como Executar

O sistema pode ser executado de duas formas, dependendo da sua preferência de ambiente:

### 1. Configuração do Ambiente (.env)
Independente da opção escolhida, configure suas credenciais no arquivo `.env` na raiz do projeto. 
> [!TIP]
> Você pode usar o arquivo [`.env.example`] como modelo: `cp .env.example .env`.

```env
DB_USER=pfXXXXXX
DB_PASSWORD=xxxxxxx
DB_HOST=oracle.fiap.com.br
DB_PORT=1521
DB_SID=ORCL
```

### Opção A: Execução Local (Conexão direta com Oracle FIAP)
Use esta opção se você já tiver o Python instalado e quiser conectar diretamente ao banco da faculdade.
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute o programa:
   ```bash
   python main.py
   ```

### Opção B: Execução via Docker
Use esta opção para rodar o sistema em um ambiente isolado.
1. No terminal, execute:
   ```bash
   docker-compose up --build
   ```
2. Para interagir com o menu após o container iniciar:
   ```bash
   docker attach caneguard_app 
   ```

---
*Desenvolvido como parte do currículo de Python da FIAP - Fase 2 (Capítulos 3 ao 6).*
