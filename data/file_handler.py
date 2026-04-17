import json
import os

class FileHandler:
    def __init__(self, base_path="storage"):
        self.base_path = base_path
        if not os.path.exists(base_path):
            os.makedirs(base_path)

    def salvar_calibracao_maquina(self, maquina_id, configuracoes):
        file_path = os.path.join(self.base_path, "config_maquinas.json")
        
        dados = {}
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                dados = json.load(f)
        
        dados[maquina_id] = configuracoes
        with open(file_path, "w") as f:
            json.dump(dados, f, indent=4)
        print(f"Configurações da máquina {maquina_id} salvas com sucesso (JSON).")

    def exportar_relatorio_final(self, nome_talhao, dados_colheita):

        file_path = os.path.join(self.base_path, f"relatorio_{nome_talhao}.txt")
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("="*40 + "\n")
            f.write(f"RELATÓRIO DE COLHEITA - CANEGUARD\n")
            f.write("="*40 + "\n")
            f.write(f"Talhão: {nome_talhao}\n")
            f.write(f"Data: {dados_colheita['data']}\n")
            f.write("-" * 20 + "\n")
            f.write(f"ATR Médio: {dados_colheita['atr']} kg/t\n")
            f.write(f"Perda de Colheita: {dados_colheita['perda_percentual']}%\n")
            f.write(f"Status da Perda: {dados_colheita['status']}\n")
            f.write(f"Condição Climática: {dados_colheita['clima']}\n")
            f.write("="*40 + "\n")
            f.write("Recomendações técnicas baseadas nos dados coletados.\n")
        
        print(f"Relatório exportado para: {file_path}")

    def listar_relatorios(self):
        """Lista arquivos de relatório (.txt) disponíveis na pasta storage."""
        if not os.path.exists(self.base_path):
            return []
        files = [f for f in os.listdir(self.base_path) if f.startswith("relatorio_") and f.endswith(".txt")]
        return sorted(files)

    def ler_relatorio(self, filename):
        """Lê e retorna o conteúdo de um arquivo de relatório específico."""
        file_path = os.path.join(self.base_path, filename)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        return None