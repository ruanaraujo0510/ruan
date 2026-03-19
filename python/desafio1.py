print("Escreva uma frase: ")
r = input()

print(f"A: {r.count("a")}, E: {r.count("e")}, I: {r.count("i")}, O: {r.count("o")}, U: {r.count("u")}")
print(f"Total de vogais: {r.count("a") + r.count("e") + r.count("i") + r.count("o") + r.count("u")}")