import pandas as pd
from utils.calculos import calcular_atr, calcular_perda_colheita, validar_float, formatar_moeda
from data.database_manager import DatabaseManager
from services.agro_api import AgroAPI
from data.file_handler import FileHandler
from datetime import datetime
import json

class CaneGuardApp:
    def __init__(self):
        self.db = DatabaseManager()
        self.api = AgroAPI()
        self.files = FileHandler()
        self.config_path = "storage/config_localizacao.json"
        self.location = self.carregar_config_localizacao()
        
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
            print("[2] Listar Talhões (Pandas)")
            print("[3] Alterar Talhão")
            print("[4] Excluir Talhão")
            print("[5] Excluir Todos os Registros")
            print("[6] Menu Técnico (Monitoramento/Ajustes)")
            print("[7] Exibir Relatórios de Colheita (TXT)")
            print("[0] Sair")
            
            opcao = input("\nEscolha uma opção: ")

            try:
                if opcao == "1":
                    self.cadastrar_talhao()
                elif opcao == "2":
                    self.listar_talhoes()
                elif opcao == "3":
                    self.alterar_talhao()
                elif opcao == "4":
                    self.excluir_talhao()
                elif opcao == "5":
                    self.excluir_todos()
                elif opcao == "6":
                    self.menu_tecnico()
                elif opcao == "7":
                    self.exibir_relatorios()
                elif opcao == "0":
                    print("Encerrando CaneGuard...")
                    break
                else:
                    print("Opção inválida.")
            except KeyboardInterrupt:
                print("\n\n[AVISO] Operação cancelada pelo usuário. Retornando ao menu...")
            except Exception as e:
                print(f"Ocorreu um erro inesperado: {e}")

    def exibir_relatorios(self):
        print("\n--- Relatórios Disponíveis (Pasta Storage) ---")
        try:
            arquivos = self.files.listar_relatorios()
            if not arquivos:
                print("Nenhum relatório TXT encontrado.")
                return

            for i, arquivo in enumerate(arquivos, 1):
                print(f"[{i}] {arquivo}")
            
            escolha = int(input("\nDigite o número do relatório para visualizar (0 para voltar): "))
            if escolha == 0:
                return
            
            if 1 <= escolha <= len(arquivos):
                conteudo = self.files.ler_relatorio(arquivos[escolha-1])
                print("\n" + "="*40)
                print(conteudo)
                print("="*40)
            else:
                print("Escolha inválida.")
        except ValueError:
            print("Entrada inválida. Digite um número.")
        except Exception as e:
            print(f"Erro ao ler relatórios: {e}")

    def menu_tecnico(self):
        while True:
            print("\n--- MENU TÉCNICO ---")
            print("[1] Registrar Monitoramento de Colheita")
            print("[2] Calibrar Máquina (JSON)")
            print("[3] Configurar Localização (CEP/Cidade)")
            print("[0] Voltar")
            
            op = input("Opção: ")
            if op == "1":
                self.registrar_colheita()
            elif op == "2":
                self.calibrar_maquina()
            elif op == "3":
                self.configurar_localizacao()
            elif op == "0":
                break
            else:
                print("Opção inválida.")

    def cadastrar_talhao(self):
        print("\n--- Cadastro de Talhão ---")
        nome = input("Nome do Talhão (ou 0 para voltar): ")
        if nome == "0":
            return
            
        area = validar_float("Área (Hectares): ")
        variedade = input("Variedade da Cana (ex: RB867515): ")
        data_p = input("Data do Plantio (AAAA-MM-DD): ")
        
        try:
            self.db.salvar_talhao(nome, area, variedade, data_p)
            print(f"Talhão '{nome}' processado.")
        except Exception as e:
            print(f"Erro ao cadastrar: {e}")

    def listar_talhoes(self):
        print("\n--- Lista de Talhões (Via Pandas) ---")
        try:
            dados = self.db.listar_talhoes()
            if not dados:
                print("Nenhum talhão cadastrado.")
                return

            df = pd.DataFrame(dados, columns=['ID', 'Nome', 'Área (ha)', 'Variedade', 'Data Plantio'])
            print(df.to_string(index=False))
        except Exception as e:
            print(f"Erro ao listar com pandas: {e}")

    def alterar_talhao(self):
        print("\n--- Alterar Talhão ---")
        self.listar_talhoes()
        try:
            id_t = int(input("Digite o ID do talhão que deseja alterar (0 para voltar): "))
            if id_t == 0:
                return
            
            nome = input("Novo Nome: ")
            area = validar_float("Nova Área (Hectares): ")
            variedade = input("Nova Variedade: ")
            data_p = input("Nova Data do Plantio (AAAA-MM-DD): ")
            
            self.db.atualizar_talhao(id_t, nome, area, variedade, data_p)
        except ValueError:
            print("Entrada inválida. Digite um ID numérico.")
        except Exception as e:
            print(f"Erro ao alterar: {e}")

    def excluir_talhao(self):
        print("\n--- Excluir Talhão ---")
        self.listar_talhoes()
        try:
            id_t = int(input("Digite o ID do talhão que deseja excluir (0 para voltar): "))
            if id_t == 0:
                return
            
            confirmar = input(f"Tem certeza que deseja excluir o talhão {id_t}? (S/N): ").upper()
            if confirmar == 'S':
                self.db.excluir_talhao(id_t)
            else:
                print("Operação cancelada.")
        except ValueError:
            print("ID inválido.")
        except Exception as e:
            print(f"Erro ao excluir: {e}")

    def excluir_todos(self):
        print("\n--- EXCLUIR TODOS OS REGISTROS ---")
        print("AVISO: Esta ação é irreversível e apagará todos os talhões e monitoramentos!")
        confirmar = input("Digite 'CONFIRMAR' para prosseguir ou pressione ENTER para voltar: ")
        if confirmar.upper() == 'CONFIRMAR':
            try:
                self.db.excluir_todos_talhoes()
            except Exception as e:
                print(f"Erro ao excluir tudo: {e}")
        else:
            print("Operação cancelada.")

    def registrar_colheita(self):
        print("\n--- Monitoramento de Colheita ---")
        talhoes = self.db.listar_talhoes()
        if not talhoes:
            print("Nenhum talhão cadastrado. Cadastre um primeiro.")
            return

        for t in talhoes:
            print(f"ID: {t[0]} | Nome: {t[1]} | Variedade: {t[3]}")
        
        try:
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
            lat = self.location.get("lat", -21.17)
            lon = self.location.get("lon", -47.81)
            clima = self.api.get_weather(lat, lon)
            
            print("\n" + "-"*20)
            print(f"RESULTADOS PARA O TALHÃO {id_t}:")
            print(f"Localização: {self.location.get('endereco', 'Ribeirão Preto (Padrão)')}")
            print(f"ATR Calculado: {atr} kg/t")
            print(f"Perda Estimada: {perda_info['percentual']}% ({perda_info['status']})")
            print(f"Clima Atual: {clima['temp']}°C, {clima['description']}")
            print("-"*20)

            # Exportar Relatório (Texto)
            resumo = {
                "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "atr": atr,
                "perda_percentual": perda_info['percentual'],
                "status": perda_info['status'],
                "clima": f"{clima['temp']}C - {clima['description']}"
            }
            self.files.exportar_relatorio_final(f"Talhao_{id_t}", resumo)
        except ValueError:
            print("Entrada inválida.")
        except Exception as e:
            print(f"Erro no monitoramento: {e}")

    def configurar_localizacao(self):
        print("\n--- Configurar Localização da Fazenda ---")
        print("Informe o CEP ou Cidade/Estado para buscar as coordenadas.")
        query = input("CEP ou Cidade (ex: 14010-000 ou Ribeirão Preto, SP): ")
        
        if not query:
            print("Entrada cancelada.")
            return

        print("Buscando localização...")
        resultado = self.api.get_coordinates(query)
        
        if resultado:
            print(f"\nLocalização encontrada:")
            print(f"Endereço: {resultado['display_name']}")
            print(f"Coordenadas: Lat {resultado['lat']}, Lon {resultado['lon']}")
            
            confirmar = input("\nConfirmar esta localização? (S/N): ").upper()
            if confirmar == 'S':
                self.location = {
                    "lat": resultado["lat"],
                    "lon": resultado["lon"],
                    "endereco": resultado["display_name"],
                    "data_atualizacao": datetime.now().isoformat()
                }
                self.salvar_config_localizacao()
                print("Configuração salva com sucesso!")
            else:
                print("Operação cancelada.")
        else:
            print("Não foi possível encontrar a localização informada. Verifique a conexão ou o termo digitado.")

    def carregar_config_localizacao(self):
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar configuração de localização: {e}")
        return {"lat": -21.17, "lon": -47.81, "endereco": "Ribeirão Preto (Padrão)"}

    def salvar_config_localizacao(self):
        try:
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.location, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Erro ao salvar configuração: {e}")

if __name__ == "__main__":
    app = CaneGuardApp()
    app.menu_principal()
