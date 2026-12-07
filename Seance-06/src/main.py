#coding:utf8

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy
import scipy.stats
import os

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding = "utf-8") as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

def afficherRegression(x, y, regression, titre, nomx, nomy, nomfichier):
    """Nuage de points + droite de régression y = a * x + b, enregistré en .png"""
    plt.figure()
    plt.scatter(x, y, s=15, label="Territoires")
    xs = np.linspace(min(x), max(x), 100)
    plt.plot(xs, regression.slope * xs + regression.intercept, color="red",
             label="y = " + str(round(regression.slope, 3)) + " x + " + str(round(regression.intercept)))
    plt.title(titre + " (r = " + str(round(regression.rvalue, 3)) + ")")
    plt.xlabel(nomx)
    plt.ylabel(nomy)
    plt.legend()
    plt.savefig(nomfichier)
    plt.close()
    print("Image créée :", nomfichier)

# Question 1
print("Question 1")

# "year" : année
# "origin_id" : code ISO du territoire d'origine
# "export_val" : exportations en USD
# "import_val" : importations en USD
# "export_ton" : exportations en tonnes
# "import_ton" : importations en tonnes
donnees = ouvrirUnFichier("./data/Afrique-Total-2024.csv")
annee = donnees["year"]
territoires = donnees["origin_id"]
export_val = donnees["export_val"]
import_val = donnees["import_val"]
export_ton = donnees["export_ton"]
import_ton = donnees["import_ton"]
print(donnees)

# Question 2
print("Question 2")
# Calcul de la régression linéaire pour la méthode des moindres carrées 1
# Comme demandé : x = importations, y = exportations (en dollars courants)
regression1 = scipy.stats.linregress(import_val, export_val)

# Calcul de la droite de régression 1
print("Régression 1 (USD) : exportations = " + str(round(regression1.slope, 4)) + " x importations + " + str(round(regression1.intercept, 2)))

# Calcul de la régression linéaire pour la méthode des moindres carrées 2
# Même chose en tonnes
regression2 = scipy.stats.linregress(import_ton, export_ton)

# Calcul de la droite de régression 2
print("Régression 2 (tonnes) : exportations = " + str(round(regression2.slope, 4)) + " x importations + " + str(round(regression2.intercept, 2)))

# Que se passe-t-il si on inverse x et y ?
regression1_inverse = scipy.stats.linregress(export_val, import_val)
regression2_inverse = scipy.stats.linregress(export_ton, import_ton)
print("Régression 1 inversée (USD) : importations = " + str(round(regression1_inverse.slope, 4)) + " x exportations + " + str(round(regression1_inverse.intercept, 2)))
print("Régression 2 inversée (tonnes) : importations = " + str(round(regression2_inverse.slope, 4)) + " x exportations + " + str(round(regression2_inverse.intercept, 2)))
# Les pentes changent (ce ne sont pas les inverses l'une de l'autre), mais r reste le même.
# Le produit des deux pentes est égal à r² :
print("Produit des pentes USD =", round(regression1.slope * regression1_inverse.slope, 4), "- r² =", round(regression1.rvalue ** 2, 4))
print("Produit des pentes tonnes =", round(regression2.slope * regression2_inverse.slope, 4), "- r² =", round(regression2.rvalue ** 2, 4))

# Question 3
print("Question 3")
# Calcul du coefficient de corrélation 1
correlation1 = scipy.stats.pearsonr(import_val, export_val)
print("Corrélation USD : r =", round(correlation1.statistic, 4), "- p-value =", correlation1.pvalue)

# Calcul du coefficient de corrélation 2
correlation2 = scipy.stats.pearsonr(import_ton, export_ton)
print("Corrélation tonnes : r =", round(correlation2.statistic, 4), "- p-value =", correlation2.pvalue)

# Question 4
print("Question 4")
os.makedirs("img", exist_ok=True)
# Calcul du graphique 1
afficherRegression(import_val, export_val, regression1, "Régression USD 2024",
                   "Importations (USD)", "Exportations (USD)", "img/regression-1-usd.png")

# Calcul du graphique 2
afficherRegression(import_ton, export_ton, regression2, "Régression tonnes 2024",
                   "Importations (tonnes)", "Exportations (tonnes)", "img/regression-2-tonnes.png")

# Calcul du graphique 3 : les deux droites (normale et inversée) sur le même graphique en USD
plt.figure()
plt.scatter(import_val, export_val, s=15, label="Territoires")
xs = np.linspace(min(import_val), max(import_val), 100)
plt.plot(xs, regression1.slope * xs + regression1.intercept, color="red", label="Exportations en fonction des importations")
# La droite inversée s'écrit import = a' * export + b', donc export = (import - b') / a'
plt.plot(xs, (xs - regression1_inverse.intercept) / regression1_inverse.slope, color="green", label="Importations en fonction des exportations")
plt.title("Les deux droites de régression (USD 2024)")
plt.xlabel("Importations (USD)")
plt.ylabel("Exportations (USD)")
plt.legend()
plt.savefig("img/regression-3-deux-droites.png")
plt.close()
print("Image créée : img/regression-3-deux-droites.png")

# Question bonus
print("Question Bonus")
# On refait la même chose pour toutes les années de 1995 à 2024.
# Les sorties sont rangées dans img/bonus (graphiques) et csv (tableau des résultats).
os.makedirs("img/bonus", exist_ok=True)
os.makedirs("csv", exist_ok=True)
resultats = []
for an in range(1995, 2025):
    fichier = ouvrirUnFichier("./data/Afrique-Total-" + str(an) + ".csv")
    fichier.columns = fichier.columns.str.lower()   # certains fichiers écrivent "Export_ton" avec une majuscule
    reg_usd = scipy.stats.linregress(fichier["import_val"], fichier["export_val"])
    reg_ton = scipy.stats.linregress(fichier["import_ton"], fichier["export_ton"])
    resultats.append([an, len(fichier),
                      round(reg_usd.slope, 4), round(reg_usd.intercept, 2), round(reg_usd.rvalue, 4),
                      round(reg_ton.slope, 4), round(reg_ton.intercept, 2), round(reg_ton.rvalue, 4)])
    afficherRegression(fichier["import_val"], fichier["export_val"], reg_usd, "Régression USD " + str(an),
                       "Importations (USD)", "Exportations (USD)", "img/bonus/regression-usd-" + str(an) + ".png")
    afficherRegression(fichier["import_ton"], fichier["export_ton"], reg_ton, "Régression tonnes " + str(an),
                       "Importations (tonnes)", "Exportations (tonnes)", "img/bonus/regression-tonnes-" + str(an) + ".png")

tableau = pd.DataFrame(resultats, columns=["annee", "nb_territoires",
                                           "pente_usd", "ordonnee_usd", "r_usd",
                                           "pente_tonnes", "ordonnee_tonnes", "r_tonnes"])
print(tableau.to_string())
tableau.to_csv("csv/regressions-1995-2024.csv", index=False)
print("Fichier créé : csv/regressions-1995-2024.csv")

# Évolution du coefficient de corrélation dans le temps
plt.figure()
plt.plot(tableau["annee"], tableau["r_usd"], marker="o", label="r (USD)")
plt.plot(tableau["annee"], tableau["r_tonnes"], marker="o", label="r (tonnes)")
plt.title("Évolution du coefficient de corrélation (1995-2024)")
plt.xlabel("Année")
plt.ylabel("r")
plt.legend()
plt.savefig("img/bonus/evolution-correlation.png")
plt.close()
print("Image créée : img/bonus/evolution-correlation.png")