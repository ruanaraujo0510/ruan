import random
t = 1

num = random.randint(1,20)
print("Oi, lindinho, eu tenho um numerozinho aqui viu... você tem 5 chances pra tentar descobrir viu :-3")
print("Pode aperta o enter ai quando tiver pronto ok ;)")
input()


while t <= 10000:

    print(f"Tentativa {t}:")
    g = int(input())
    if(g == num):
        print("Você acertou lindinho, parabéns!")
        break
    else:
        print(f"Ops, aqui vai uma diquinhazinha :3")
        if(g > num):
            print("O seu número é maiorzinho do que o verdade")
        elif(g < num):
            print("O seu número é menorzinho pequenininho do que o real de fato")

    t += 1