
lista_arquivos = os.listdir()  
# Lista todos os arquivos e pastas no diretório atual

for arquivo in lista_arquivos:  
# Para cada item listado no diretório

    if os.path.isfile(arquivo):  
# Verifica se o item é um arquivo (não uma pasta)
        extensao = arquivo.split('.')[-1].lower() 
# Pega a extensão do arquivo (tudo após o último ponto) e converte para minúscula
        
        if not os.path.exists(extensao):  
# Verifica se não existe uma pasta com o nome da extensão
            os.makedirs(extensao)          
# Cria uma pasta com o nome da extensão (ex: 'txt', 'jpg')
            
        destino = os.path.join(extensao, arquivo)  
# Define o caminho destino: pasta/extensão + nome do arquivo
        os.rename(arquivo, destino)                 
# Move o arquivo para a pasta criada, renomeando seu caminho
