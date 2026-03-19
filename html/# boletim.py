# boletim
numero_secreto = 50

palpite = int(input("qual numero que Voce acha que é"))


if palpite == numero_secreto:
    print("certo")
elif palpite < numero_secreto:
    print("é maior")
    

else:
    print("é menor")
