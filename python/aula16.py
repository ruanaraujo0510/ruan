from bs4 import BeautifulSoup as bs
import requests as r 

# try:

#     url = "https://www.uol.com.br"

# except Exception as erro:
#     print(erro)


# else:
# # fazendo a requisição da Pagina
#     resposta = r.get(url)

# sopa = bs(resposta.content, "html.parser")

# print(sopa.prettify())



try:

    url = "https://pt.wikipedia.org/wiki/educa%C3%A7%C3%A3o"
    palavras = input("digite as palavras-chave separadas por virgula")

    keywords = []
    for palavra in palavras.split(","):
       palavra_limpa =palavra.strip()
       palavra_minuscula = palavra_limpa.lower()
       keywords.append(palavra_minuscula)
    
    resposta = r.get(url)

except Exception as erro:
    print(f"erro: {erro}")

else:
   

 sopa = bs(resposta.content, "html.parser")


keywords = ["free fire", "valorant", "lol","luta","fifa"]

for paragrafo in sopa.find_all("body"):
   for palavra in keywords:
      for trecho in paragrafo.stripped_strings:
         if palavra.upper() in trecho.upper():
            print(f"noticias: {palavra.upper()}")
            print(trecho, "\n")