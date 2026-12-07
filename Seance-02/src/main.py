#coding:utf8

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import os

def listedesterritoires(territoiretest, exportationUSD, importationUSD):
    listedesterritoires = [[territoiretest[0], 0]]
    pos = 0
    for element in range(0,len(territoiretest)):
        if territoiretest[element] != listedesterritoires[pos][0]:
            listedesterritoires.append([territoiretest[element], element])
            pos += 1
    lignes = []
    for element in range(1,len(listedesterritoires)):
        lignes.append(listedesterritoires[element][1] - 1)
    lignes.append(len(territoiretest))
    liste = []
    for element in range(0,len(listedesterritoires)):
        liste.append([listedesterritoires[element][0], listedesterritoires[element][1], lignes[element]])
    totalparterritoire = []
    for element in range(0,len(liste)):
        totalparterritoire.append([liste[element][0], exportationUSD[liste[element][1]:liste[element][2]].sum(), importationUSD[liste[element][1]:liste[element][2]].sum()])
    return totalparterritoire

def nettoyage(colonne):
    colonne2 = []
    for element in colonne:
        if element == 'Sans objet' or element =='-':
            colonne2.append(float(0))
        else:
            colonne2.append(float(element))
    return colonne2

def getliste(territoiretest):
    listedesterritoires = [[territoiretest[0], 0]]
    pos = 0
    for element in range(0,len(territoiretest)):
        if territoiretest[element] != listedesterritoires[pos][0]:
            listedesterritoires.append([territoiretest[element], element])
            pos += 1
    lignes = []
    for element in range(1,len(listedesterritoires)):
        lignes.append(listedesterritoires[element][1] - 1)
    lignes.append(len(territoiretest))
    liste = []
    for element in range(0,len(listedesterritoires)):
        liste.append([listedesterritoires[element][0], listedesterritoires[element][1], lignes[element]])
    return liste

# Question 4
print("Question 4")
# Source des données : https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37
with open("./data/Afrique-2024.csv", "r", encoding="utf-8") as fichier:
    contenu = pd.read_csv(fichier, low_memory=False)

# Question 5
print("Question 5")
print(pd.DataFrame(contenu))

# Question 6
print("Question 6")
nb_lignes = len(contenu)
nb_colonnes = len(contenu.columns)
print("Nombre de lignes :", nb_lignes)
print("Nombre de colonnes :", nb_colonnes)

# Question 7
print("Question 7")
print(contenu.head())

# Question 8
print("Question 8")

# Contenu des colonnes
# "year" : année
# "origin_id" : territoire de référence
# "dest_id" : territoire partenaire
# "Dist_VO (km)" : distance intercentroïde entre les deux territoires
# "hs92_Section_id" : code Section du produit
# "hs92_HS02_id" : code 2-digit du produit
# "hs92_HS04_id" : code 4-digit du produit
# "hs92_HS06_id" : code 6-digit du produit
# "export_val" : valeur des exportations du territoire de référence vers le territoire partenaire en dollars courants
# "import_val" : valeur des importations du territoire partenaire vers le territoire de référence en dollars courants
# "export_ton" : valeur des exportations du territoire de référence vers le territoire partenaire en tonnes
# "import_ton" : valeur des importations du territoire partenaire vers le territoire de référence en tonnes

# Nature statistique et type de chaque colonne :
# "year"            : int   -> qualitative (une seule modalité : 2024)
# "origin_id"       : str   -> qualitative nominale (code ISO du territoire)
# "dest_id"         : str   -> qualitative nominale (code ISO du partenaire)
# "Dist_VO (km)"    : int   -> quantitative continue (lue en str à cause de "Sans objet")
# "hs92_Section_id" : int   -> qualitative nominale (code produit, pas une quantité)
# "hs92_HS02_id"    : int   -> qualitative nominale (code produit)
# "hs92_HS04_id"    : int   -> qualitative nominale (code produit)
# "hs92_HS06_id"    : int   -> qualitative nominale (code produit)
# "export_val"      : int   -> quantitative (dollars courants)
# "import_val"      : int   -> quantitative (dollars courants)
# "export_ton"      : float -> quantitative continue (lue en str à cause des "-")
# "import_ton"      : float -> quantitative continue (lue en str à cause des "-")
print(contenu.dtypes)

# Question 9
print("Question 9")
exportations_ton = contenu["export_ton"]
importations_ton = contenu["import_ton"]
print(exportations_ton)
print(importations_ton)

# Question 10
print("Question 10")
total_exportations = 0
for valeur in exportations_ton:
    if valeur != "-":
        total_exportations += float(valeur)

total_importations = 0
for valeur in importations_ton:
    if valeur != "-":
        total_importations += float(valeur)

print("Total des exportations (tonnes) :", round(total_exportations, 2))
print("Total des importations (tonnes) :", round(total_importations, 2))

# Question 11
print("Question 11")
# a. Créer le sous-dossier img
os.makedirs("img", exist_ok=True)

# b. Sélectionner les colonnes (dans l'ordre : territoire, exportations, importations)
territoires = contenu["origin_id"]
exportations_usd = contenu["export_val"]
importations_usd = contenu["import_val"]

# c. et d. La fonction construit la liste des territoires et fait les sommes
resultats = listedesterritoires(territoires, exportations_usd, importations_usd)

# e. Un diagramme circulaire par territoire, titré avec le code ISO
for territoire in resultats:
    codeiso = territoire[0]
    total_export = int(territoire[1])
    total_import = int(territoire[2])
    print(codeiso, "- exportations :", total_export, "USD - importations :", total_import, "USD")

    plt.figure()
    plt.pie([total_export, total_import], labels=["Exportations", "Importations"], autopct="%1.1f %%")
    plt.title(codeiso.upper() + " - Commerce 2024 (dollars courants)")
    plt.savefig("img/" + codeiso + "-circulaire.png")
    plt.close()

# Questions 12 et 14
print("Questions 12 et 14")
# Nettoyage des 5 colonnes quantitatives ("-" et "Sans objet" deviennent 0)
distances = nettoyage(contenu["Dist_VO (km)"])
export_usd = nettoyage(contenu["export_val"])
import_usd = nettoyage(contenu["import_val"])
export_ton = nettoyage(contenu["export_ton"])
import_ton = nettoyage(contenu["import_ton"])

# Liste [code ISO, ligne de début, ligne de fin] pour chaque territoire
liste = getliste(contenu["origin_id"])

# Nouveau DataFrame avec les colonnes nettoyées
donnees2titre = ["distance", "export_val_2", "import_val_2", "export_ton_2", "import_ton_2"]
donnees2 = pd.DataFrame({donnees2titre[0]: distances,
                         donnees2titre[1]: export_usd,
                         donnees2titre[2]: import_usd,
                         donnees2titre[3]: export_ton,
                         donnees2titre[4]: import_ton})

# Boucle imbriquée : pour chaque colonne, puis pour chaque territoire
parametres = []
quartiles = []
deciles = []
for element in range(0, len(donnees2.columns)):
    parametres2 = []
    distanceinterquartile = []
    distanceinterdecile = []
    for element2 in range(0, len(liste)):
        codeiso = liste[element2][0]
        data2 = donnees2.iloc[liste[element2][1]:liste[element2][2], element]

        moyenne = data2.mean().round(2)
        mediane = data2.median().round(2)
        mode = data2.mode()[0].round(2)
        ecarttype = data2.std().round(2)
        ecartabsolumoyen = np.abs(data2 - data2.mean()).mean().round(2)
        etendue = (data2.max() - data2.min()).round(2)
        parametres2.append([codeiso, moyenne, mediane, mode, ecarttype, ecartabsolumoyen, etendue])

        quartile = data2.quantile([0.25, 0.75])
        distanceinterquartile.append([codeiso, (quartile[0.75] - quartile[0.25]).round(decimals=2)])
        decile = data2.quantile([0.1, 0.9])
        distanceinterdecile.append([codeiso, (decile[0.9] - decile[0.1]).round(decimals=2)])
    parametres.append(parametres2)
    quartiles.append(distanceinterquartile)
    deciles.append(distanceinterdecile)

# Question 13
print("Question 13")
for i in range(0, len(donnees2titre)):
    print("----- Paramètres de la colonne :", donnees2titre[i], "-----")
    tableau = pd.DataFrame(parametres[i], columns=["territoire", "moyenne", "mediane", "mode", "ecart_type", "ecart_absolu_moyen", "etendue"])
    print(tableau.to_string())

# Question 14
print("Question 14")
for i in range(0, len(donnees2titre)):
    print("----- Distances interquartile et interdécile :", donnees2titre[i], "-----")
    tableau = pd.DataFrame({"territoire": [q[0] for q in quartiles[i]],
                            "interquartile": [q[1] for q in quartiles[i]],
                            "interdecile": [d[1] for d in deciles[i]]})
    print(tableau.to_string())

# Question 15
print("Question 15")
# Une boîte à moustaches par colonne quantitative, avec des noms différents des diagrammes circulaires
for colonne in donnees2titre:
    plt.figure()
    plt.boxplot(donnees2[colonne], showfliers=False)
    plt.title("Boîte à moustaches : " + colonne)
    plt.savefig("img/boxplot-" + colonne + ".png")
    plt.close()
    print("Image créée : img/boxplot-" + colonne + ".png")

# Question 16
print("Question 16")
# Catégoriser les distances en 8 classes de 2 500 km : ]0, 2500], ]2500, 5000], ..., ]17500, 20000]
bornes = [0, 2500, 5000, 7500, 10000, 12500, 15000, 17500, 20000]
effectifs = [0, 0, 0, 0, 0, 0, 0, 0]
hors_classe = 0

for distance in distances:
    classe_trouvee = False
    for k in range(0, len(bornes) - 1):
        if bornes[k] < distance <= bornes[k + 1]:
            effectifs[k] += 1
            classe_trouvee = True
            break
    if classe_trouvee == False:
        hors_classe += 1

for k in range(0, len(effectifs)):
    print("]" + str(bornes[k]) + ", " + str(bornes[k + 1]) + "] :", effectifs[k])
print("Hors classe (distance = 0, c'est-à-dire 'Sans objet') :", hors_classe)

# Question bonus
print("Question bonus")

# --- Bonus 1 : diagrammes circulaires avec le vrai nom des territoires, dans img2 ---
os.makedirs("img2", exist_ok=True)
noms = pd.read_excel("./data/country_names.xls")
# Dictionnaire code ISO -> nom du territoire en français (colonne "nom")
dictionnaire_noms = {}
for i in range(0, len(noms)):
    dictionnaire_noms[noms["id_3char"][i]] = noms["nom"][i]

for territoire in resultats:
    codeiso = territoire[0]
    nom = dictionnaire_noms.get(codeiso, codeiso.upper())   # si le code n'est pas trouvé, on garde le code ISO
    plt.figure()
    plt.pie([int(territoire[1]), int(territoire[2])], labels=["Exportations", "Importations"], autopct="%1.1f %%")
    plt.title(nom + " - Commerce 2024 (dollars courants)")
    plt.savefig("img2/" + codeiso + "-circulaire.png")
    plt.close()
print("55 diagrammes circulaires créés dans img2 avec le nom des territoires")

# --- Bonus 2 : export des listes calculées en CSV et en Excel ---
os.makedirs("csv", exist_ok=True)
os.makedirs("xlsx", exist_ok=True)

def exporter(tableau, nomfichier):
    """Enregistre un DataFrame en .csv dans csv/ et en .xlsx dans xlsx/"""
    tableau.to_csv("csv/" + nomfichier + ".csv", index=False, encoding="utf-8")
    tableau.to_excel("xlsx/" + nomfichier + ".xlsx", index=False)
    print("Fichiers créés : csv/" + nomfichier + ".csv et xlsx/" + nomfichier + ".xlsx")

# Totaux des exportations et importations par territoire (question 11)
totaux = pd.DataFrame({"code_iso": [t[0] for t in resultats],
                       "territoire": [dictionnaire_noms.get(t[0], t[0].upper()) for t in resultats],
                       "exportations_usd": [int(t[1]) for t in resultats],
                       "importations_usd": [int(t[2]) for t in resultats]})
exporter(totaux, "totaux-par-territoire")

# Paramètres statistiques, distances interquartile et interdécile (questions 12 à 14), un fichier par colonne
for i in range(0, len(donnees2titre)):
    tableau = pd.DataFrame(parametres[i], columns=["code_iso", "moyenne", "mediane", "mode", "ecart_type", "ecart_absolu_moyen", "etendue"])
    tableau.insert(1, "territoire", [dictionnaire_noms.get(c, c.upper()) for c in tableau["code_iso"]])
    tableau["interquartile"] = [q[1] for q in quartiles[i]]
    tableau["interdecile"] = [d[1] for d in deciles[i]]
    exporter(tableau, "parametres-" + donnees2titre[i])

# Classes de distances (question 16)
classes = pd.DataFrame({"classe": ["]" + str(bornes[k]) + ", " + str(bornes[k + 1]) + "]" for k in range(0, len(effectifs))] + ["hors classe (Sans objet)"],
                        "effectif": effectifs + [hors_classe]})
exporter(classes, "classes-de-distances")
