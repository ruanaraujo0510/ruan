import math
print(math.pow(2,3))

#arredondando valores
print(math.ceil(2.5))
print(math.trunc(2.5))
print(dir(math))
print(help(math.pow))
help(math.trunc)
help(math.ceil)


import os

#os.remove("teste.txt")

#verifica se o arquivo existe para depois remover 

import os 
if os.path.exists("arquivo.txt"):
    os.remove("arquivo.txt")
else:
    print("o arquivo não existe")



from modulos import minhacalculadora

minhacalculadora.soma(10,10)
