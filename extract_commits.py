# Passo 3
# Extrai os commits baseando-se nas palavras chaves

import os
from git import Repo, GitCommandError
import logging

# Configuração de logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Palavras-chave para identificar commits de correção de defeitos (em inglês e português)
KEYWORDS = ['fix', 'bug', 'defect', 'correction', 'patch', 'fixes', 'fixed', 'bugfix']

def extrair_dados_repositorio(repo_path, output_dir):
    """
    Extrai mensagens de commit e diffs de um repositório Git,
    filtrando por palavras-chave relacionadas a correções de defeitos.

    Args:
        repo_path (str): O caminho para o repositório Git local.
        output_dir (str): O diretório onde os dados extraídos serão salvos.
    """
    try:
        repo = Repo(repo_path)
    except GitCommandError as e:
        logging.error(f"Erro ao acessar o repositório em {repo_path}: {e}")
        return
    except Exception as e:
        logging.error(f"Repositório Git inválido ou não encontrado em {repo_path}: {e}")
        return

    repo_name = os.path.basename(repo_path)
    repo_output_dir = os.path.join(output_dir, repo_name)
    os.makedirs(repo_output_dir, exist_ok=True)

    logging.info(f"Processando o repositório: {repo_name}")

    commits_processados = 0
    for commit in repo.iter_commits():
        mensagem_commit = commit.message.lower()

        if any(keyword in mensagem_commit for keyword in KEYWORDS):
            try:
                # O diff é obtido comparando o commit com seu pai
                diff = commit.tree.diff(commit.parents[0], create_patch=True) if commit.parents else ''

                if diff:
                    diff_content = "\n".join([d.diff.decode('utf-8', 'ignore') for d in diff])
                    output_filename = os.path.join(repo_output_dir, f"{commit.hexsha}.txt")

                    with open(output_filename, 'w', encoding='utf-8') as f:
                        f.write(f"Commit: {commit.hexsha}\n")
                        f.write(f"Autor: {commit.author}\n")
                        f.write(f"Data: {commit.authored_datetime}\n")
                        f.write("Mensagem:\n")
                        f.write(commit.message)
                        f.write("\n\n--- Diff ---\n")
                        f.write(diff_content)

                    commits_processados += 1

            except Exception as e:
                logging.error(f"Erro ao processar o commit {commit.hexsha} em {repo_name}: {e}")

    logging.info(f"Processamento de {repo_name} concluído. {commits_processados} commits de correção de defeitos encontrados.")

def main():
    """
    Função principal que localiza os repositórios e inicia o processo de extração.
    """
    pasta_repositorios = "repo_clonados"
    pasta_saida = "dados_commits_para_gemini"

    if not os.path.isdir(pasta_repositorios):
        logging.error(f"O diretório '{pasta_repositorios}' não foi encontrado.")
        return

    os.makedirs(pasta_saida, exist_ok=True)

    for nome_repo in os.listdir(pasta_repositorios):
        caminho_repo = os.path.join(pasta_repositorios, nome_repo)
        if os.path.isdir(caminho_repo):
            extrair_dados_repositorio(caminho_repo, pasta_saida)

if __name__ == "__main__":
    main()