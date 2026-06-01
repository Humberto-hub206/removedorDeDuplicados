import os

def remover_duplicados(caminho):
    arquivos = os.listdir(caminho)
    arquivos_unicos = set()
    arquivos_duplicados = []
    if not arquivos:
        print("A pasta está vazia.")
        return
    for arquivo in arquivos:
        if not os.path.isfile(os.path.join(caminho, arquivo)):
            continue
        if arquivo in arquivos_unicos:
            arquivos_duplicados.append(arquivo)
        else:
            arquivos_unicos.add(arquivo)

    for arquivo in arquivos_duplicados:
        caminho_arquivo = os.path.join(caminho, arquivo)
        os.remove(caminho_arquivo)
        print(f"Arquivo duplicado removido: {caminho_arquivo}")
try:
    caminho = input("Digite o caminho da pasta: ")
    remover_duplicados(caminho)
except FileNotFoundError:
    print("O caminho especificado não existe.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")