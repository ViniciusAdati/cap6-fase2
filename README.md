# CaneGuard: Otimização da Colheita de Cana-de-Açúcar

## Objetivo e Contexto do Agronegócio
O agronegócio é o motor da economia brasileira, focado aqui na **Cana-de-Açúcar** e no desafio das **perdas na colheita mecanizada**. O **CaneGuard** visa mitigar esse problema através do monitoramento técnico rigoroso, integrando dados de campo, laboratório e clima (via API OpenWeather), com persistência completa em banco de dados Oracle.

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
