import os
def contar_linhas_gerador(caminho_do_arquivo):
    try:
        with open(caminho_do_arquivo, 'r', encoding='utf-8', errors='replace') as arquivo:
            return sum(1 for line in arquivo)
    except FileNotFoundError:
        return "Arquivo não encontrado."
    except Exception as e:
        return f"Ocorreu um erro: {e}"

caminho_da_pasta = 'seu_caminho'
total_geral = 0

print(f"Analisando arquivos na pasta: '{caminho_da_pasta}'\n")

for nome_do_item in os.listdir(caminho_da_pasta):
    caminho_completo = os.path.join(caminho_da_pasta, nome_do_item)
    
    if os.path.isfile(caminho_completo):
        resultado = contar_linhas_gerador(caminho_completo)
        if isinstance(resultado, int):
            print(f"{nome_do_item} \n {resultado}")
            total_geral += resultado
        else:
            print(f"Erro ao processar o arquivo '{nome_do_item}': {resultado}")

print("\n--- Processamento Concluído ---")
print(f"O número total de linhas em todos os arquivos na pasta é: {total_geral}")