import sys
from utils.calculos import calcular_atr, calcular_perda_colheita, validar_float, formatar_moeda
from data.database_manager import DatabaseManager
from services.agro_api import AgroAPI
from data.file_handler import FileHandler
from datetime import datetime

class CaneGuardApp:
    def __init__(self):
        self.db = DatabaseManager()
        self.api = AgroAPI()
        self.files = FileHandler()
        # Inicializa o banco (cria tabelas se necessário)
        try:
            self.db.init_db()
        except Exception:
            print("Aviso: Não foi possível conectar ao Oracle. Algumas funções de persistência estarão limitadas.")

    def menu_principal(self):
        while True:
            print("\n" + "="*30)
            print("      CANEGUARD - AGRO V1.0")
            print("="*30)
            print("[1] Cadastrar Novo Talhão")
            print("[2] Registrar Monitoramento de Colheita")
            print("[3] Calibrar Máquina (JSON)")
            print("[4] Listar Talhões")
            print("[0] Sair")
            
            opcao = input("\nEscolha uma opção: ")

            if opcao == "1":
                self.cadastrar_talhao()
            elif opcao == "2":
                self.registrar_colheita()
            elif opcao == "3":
                self.calibrar_maquina()
            elif opcao == "4":
                self.listar_talhoes()
            elif opcao == "0":
                print("Encerrando CaneGuard...")
                break
            else:
                print("Opção inválida.")

    def cadastrar_talhao(self):
        print("\n--- Cadastro de Talhão ---")
        nome = input("Nome do Talhão: ")
        area = validar_float("Área (Hectares): ")
        variedade = input("Variedade da Cana (ex: RB867515): ")
        data_p = input("Data do Plantio (AAAA-MM-DD): ")
        
        try:
            self.db.salvar_talhao(nome, area, variedade, data_p)
            print(f"Talhão '{nome}' cadastrado com sucesso no Oracle!")
        except Exception as e:
            print(f"Erro ao salvar no banco: {e}")

    def registrar_colheita(self):
        print("\n--- Monitoramento de Colheita ---")
        talhoes = self.db.listar_talhoes()
        if not talhoes:
            print("Nenhum talhão cadastrado. Cadastre um primeiro.")
            return

        for t in talhoes:
            print(f"ID: {t[0]} | Nome: {t[1]} | Variedade: {t[2]}")
        
        id_t = int(input("Selecione o ID do Talhão: "))
        
        # Dados para ATR
        print("\n[Dados de Laboratório]")
        pol = validar_float("Pol da Cana (%): ")
        pureza = validar_float("Pureza do Caldo (%): ")
        fibra = validar_float("Fibra da Cana (%): ")
        atr = calcular_atr(pol, pureza, fibra)
        
        # Dados para Perda
        print("\n[Amostragem de Campo]")
        peso_g = validar_float("Peso de resíduos encontrados (gramas): ")
        area_m2 = validar_float("Área da amostra (m2, padrão 10): ")
        tch = validar_float("Produtividade Esperada (TCH - Ton/ha): ")
        
        perda_info = calcular_perda_colheita(peso_g, area_m2, tch)
        
        # Dados de Clima (API)
        clima = self.api.get_weather(-21.17, -47.81) # Coordenadas padrão RP - SP
        
        print("\n" + "-"*20)
        print(f"RESULTADOS PARA O TALHÃO {id_t}:")
        print(f"ATR Calculado: {atr} kg/t")
        print(f"Perda Estimada: {perda_info['percentual']}% ({perda_info['status']})")
        print(f"Clima Atual: {clima['temp']}°C, {clima['description']}")
        print("-"*20)

        # Persistência
        try:
            print("Dados processados. Gerando relatório TXT...")
            
            # Exportar Relatório (Texto)
            resumo = {
                "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "atr": atr,
                "perda_percentual": perda_info['percentual'],
                "status": perda_info['status'],
                "clima": f"{clima['temp']}C - {clima['description']}"
            }
            self.files.exportar_relatorio_final(f"Talhao_{id_t}", resumo)
            
        except Exception as e:
            print(f"Erro na persistência: {e}")

    def calibrar_maquina(self):
        print("\n--- Calibração de Máquina (Configurações JSON) ---")
        m_id = input("ID da Máquina: ")
        velocidade = validar_float("Velocidade de Avanço (km/h): ")
        rotacao = validar_float("Rotação do Extrator (RPM): ")
        
        config = {
            "velocidade": velocidade,
            "rotacao_extrator": rotacao,
            "data_ultima_calibracao": datetime.now().isoformat()
        }
        self.files.salvar_calibracao_maquina(m_id, config)

    def listar_talhoes(self):
        print("\n--- Lista de Talhões Cadastrados ---")
        try:
            dados = self.db.listar_talhoes()
            for d in dados:
                print(f"ID: {d[0]} | Nome: {d[1]} | Variedade: {d[2]}")
        except Exception as e:
            print(f"Erro ao listar: {e}")

if __name__ == "__main__":
    app = CaneGuardApp()
    app.menu_principal()
