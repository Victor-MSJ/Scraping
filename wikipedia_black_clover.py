import requests
from bs4 import BeautifulSoup

url = "https://es.wikipedia.org/wiki/Black_Clover"

headers = {
    "User-Agent": "Mozilla/5.0 (educational-script; contact: 2025-0243@unad.edu.do)"
}
respuesta = requests.get(url, headers=headers)

soup = BeautifulSoup(respuesta.text, "html.parser")

print(respuesta.status_code)
print(respuesta.text[:1000])

titulo = soup.find("h1").text
print("Titulo:", titulo)

parrafos = soup.find_all("p")

for i in range(1, 4):
    print(parrafos[i].text)

secciones = soup.find_all("h2")

for seccion in secciones:
    print(seccion.text)

with open("black_clover_info.text", "w", encoding="utf-8") as archivo:
    archivo.write(titulo + "\n\n")

    for p in parrafos[1:4]:
        archivo.write(p.text + "\n")