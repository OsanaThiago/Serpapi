import time
from serpapi import GoogleSearch
import pprint
import requests

key = ""
cidadeEstado = "cidade, estado"
procura = "mercado"
n_pags = 5

def search():
  search = GoogleSearch({
      "q": f" {procura} {cidadeEstado}",
      "engine": "google_maps",
      "location": cidadeEstado,
      "api_key": key,
      "hl": "pt-br",
      "gl": "br",
      "z": 11
    })
  return search

result = search().get_dict()
pagina = 1
nome_empresa = []

while pagina <= n_pags:
  infos = result.get("local_results","sem mais locais")

  print(f"\n----- PÁGINA {pagina}-----")
  for info in infos:
    if info.get("title") not in nome_empresa:
      print(info.get("title","")," | " ,end=" ")
      print(info.get("type",""), " | ", end="")
      print(info.get("phone",""))
      nome_empresa.append(info.get("title"))

  #verificar se tem nova página
  if result.get("serpapi_pagination") == None:
    print("\nSem mais páginas")
    break

  #pegando a nova página 
  newpage = result.get("serpapi_pagination").get("next")

  if not newpage:
    print("Sem mais páginas")
    break

  newpage += f"&api_key={key}"
  time.sleep(2)
  result = requests.get(newpage).json()
  pagina +=1