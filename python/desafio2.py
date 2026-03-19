aa = ""
ab = ""

while aa != "." or ab != ".":

    print("Digite um item (ou '.' para sair):")
    aa = input()
    print(f"Quantidade de {aa}: ")
    ab = input()

    dicionario = {aa:ab,'':'','':''}