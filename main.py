
from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file, 'html.parser')

titre_page = soup.title.string
titre_site = soup.find("h1", id="titre").string

print(titre_page)
print(titre_site)

produits = soup.find_all("li", class_="product")
liste_produits = []
for x in produits:
    nom_produit = x.find("h2").string
    prix_produit = x.find("p", class_="price").string
    prix_nettoye = prix_produit.split(":")[1].replace("€", "").strip()
    description = x.find_all("p")[1].string
    print(nom_produit)
    print(prix_produit)
    print(prix_nettoye)
    print(description, "\n")

    prix_dollar = float(prix_nettoye) * 1.2
    info_produit = {
        "nom": nom_produit,
        "prix": f"{prix_dollar:.2f}$",
        "description": description
    }
    liste_produits.append(info_produit)

print("--- Liste des produits stockés ---")
print(liste_produits)