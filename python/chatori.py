def saudacoes(nome):
    import random
    frases = ["bom dia!, meu nome é"+ nome + ". como você vai?", "olá", "oi, tudo bem?"]
    print(frases[random.randint(0,2)])

def recebetexto():
        texto = "cliente: " + input("cliente: ").lower()
        palavraproibida = ["palmeiras"]
        for p in palavraproibida:
            if p in texto:
                print("não vem não! me respeita!")
                return recebetexto()
        return texto
    
def buscaresposta(nome, texto):
    with open("Baseconhecimento.txt", "a+") as conhecimento:
        conhecimento.seek(0)
        while True:
            viu = conhecimento.readline()
            if viu !="":
                if texto.replace("cliente: ","") == "tchau":
                    print(nome+ ":volte sempre!")
                    return "fim"   
            else:  
                if viu.strip() == texto.strip():
                    proximalinha = conhecimento.readline()
                    if "chatbot: " in proximalinha:
                            return proximalinha
                    else:
                        print("Me desculpe, Não sei oque falar")
                        conhecimento.write("\n" + texto)
                        resposta_user = input("O que esperava?\n")
                        conhecimento.write("\n" + "chatbot: " + resposta_user)
                        return "hum..."
                        
def exiberesposta(resposta, nome):
    print(resposta.replace("chatbot", nome))
    if resposta == "fim":
        return "fim"
    return "continua"
                        
def main():
    nome = "Ruan "
    saudacoes(nome)

    while True:
        texto = recebetexto()
        resposta = buscaresposta(nome, texto)
        resultado = exiberesposta(resposta, nome)
        if resultado == "fim":
            break
                              
main()

                            
                        