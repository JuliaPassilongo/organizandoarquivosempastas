import os

cwd = os.getcwd()

lista_pastas = [i for i in os.listdir(cwd) if os.path.isdir(i)]

for pasta in lista_pastas:
    path = os.path.join(cwd, pasta)   
    arquivos = os.listdir(path)
    for arquivo in arquivos:
        from_path = os.path.join(path, arquivo)
        to_path = os.path.join(cwd, arquivo)
        os.replace(from_path, to_path)
    os.rmdir(path)
    