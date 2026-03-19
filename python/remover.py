import os

#os.remove("teste.txt")

#verifica se o arquivo existe para depois remover 

import os 
if os.path.exists("arquivo.txt"):
    os.remove("arquivo.txt")
else:
    print("o arquivo não existe")