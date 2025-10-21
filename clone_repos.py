# Passo 2
# Clona os repositórios ETL encontrados 

import os
import subprocess
import pandas as pd

# Caminho do arquivo Excel
excel_path = "repo_ETL.xlsx"

# Diretório onde os repositórios serão clonados
clone_dir = "repo_clonados"

# Cria o diretório se ele não existir
os.makedirs(clone_dir, exist_ok=True)

# Lê a planilha
try:
    df = pd.read_excel(excel_path)
except Exception as e:
    print(f"Erro ao ler o arquivo Excel: {e}")
    exit()

# Verifica se a coluna "nome" existe
if "url" not in df.columns:
    print("A coluna 'url' não foi encontrada no arquivo Excel.")
    exit()

# Itera pelas URLs e clona os repositórios
for url in df["url"].dropna():
    try:
        repo_name = url.strip().split("/")[-1].replace(".git", "")
        repo_path = os.path.join(clone_dir, repo_name)

        if os.path.exists(repo_path):
            print(f"[IGNORADO] Repositório '{repo_name}' já clonado.")
            continue

        print(f"[CLONANDO] {url}")
        subprocess.run(["git", "clone", url, repo_path], check=True)
        print(f"[SUCESSO] Repositório clonado em: {repo_path}")

    except subprocess.CalledProcessError:
        print(f"[ERRO] Falha ao clonar o repositório: {url}")
    except Exception as e:
        print(f"[ERRO] {e}")

print("\nProcesso concluído.")
