import os

lista_arquivos = os.listdir()

for arquivo in lista_arquivos:
    if os.path.isfile(arquivo):
        extensao = arquivo.split('.')[-1].lower()
        
        if not os.path.exists(extensao):
            os.makedirs(extensao)
            
            destino = os.path.join(extensao, arquivo)
            os.rename(arquivo, destino)