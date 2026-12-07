#coding:utf8

import numpy as np
import pandas as pd
import scipy
import scipy.stats

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding = "utf-8") as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

def tableauDeContingence(nom, donnees):
    indexValeurs = {}
    for element in range(0,len(nom)):
        indexValeurs.update({element: nom[element]})
    return pd.DataFrame(donnees).rename(index = indexValeurs)

def sommeDesColonnes(tableau):
    colonne = list(tableau.head(0))
    sommeColonne = []
    for element in colonne:
        sommeColonne.append(tableau[element].sum())
    return sommeColonne

def sommeDesLignes(tableau):
    colonne = list(tableau.head(0))
    sommeLigne = []
    for element1 in range(0,len(tableau)):
        ligne = []
        for element2 in range(0,len(colonne)):
            ligne.append(tableau.iloc[element1, element2])
        sommeLigne.append(np.sum(list(ligne)))
    return sommeLigne

def preparerTableau(nomfichier):
    """Ouvre un fichier de scolarisation, enlève les lignes avec NaN et renvoie le tableau de contingence"""
    data = pd.DataFrame(ouvrirUnFichier(nomfichier))
    nomterritoire = list(data["Country Name"])
    primaire = list(data["SE.PRM.ENRL"])
    secondaire = list(data["SE.SEC.ENRL"])
    nonscolarise = list(data["SE.PRM.UNE"])
    nomterritoire2 = []
    dictionnaire = {"SE.PRM.ENRL": [], "SE.SEC.ENRL": [], "SE.PRM.UNE": []}
    for element in range(0, len(nomterritoire)):
        if np.isnan(primaire[element]) == False and np.isnan(secondaire[element]) == False and np.isnan(nonscolarise[element]) == False:
            nomterritoire2.append(nomterritoire[element])
            dictionnaire["SE.PRM.ENRL"].append(primaire[element])
            dictionnaire["SE.SEC.ENRL"].append(secondaire[element])
            dictionnaire["SE.PRM.UNE"].append(nonscolarise[element])
    return tableauDeContingence(nomterritoire2, dictionnaire)

def testChi2(tableau):
    """Renvoie khi-deux, p-value, degrés de liberté et phi² de Pearson (phi² = khi-deux / effectif total)"""
    resultat = scipy.stats.chi2_contingency(tableau)
    effectif_total = tableau.to_numpy().sum()
    phi2 = resultat.statistic / effectif_total
    return resultat.statistic, resultat.pvalue, resultat.dof, phi2

data = pd.DataFrame(ouvrirUnFichier("./data/Afrique-Scolarisation.csv"))
# print(data)

# "Country Name" : Nom du territoire
# "Country Code" : Code ISO du territoire
# "Continent" : Nom du continent
# "SE.PRM.ENRL" : Nombre d'enfants en primaire
# "SE.PRM.UNE" : Nombre d'enfants non scolarisés en primaire
# "SE.SEC.ENRL" : Nombre d'enfants en secondaire

# Nettoyage des données des valeurs NaN
nomdescolonnes = ["Country Name","SE.PRM.ENRL","SE.SEC.ENRL","SE.PRM.UNE"]
nomterritoire = list(data["Country Name"])
primaire = list(data["SE.PRM.ENRL"])
secondaire = list(data["SE.SEC.ENRL"])
nonscolarise = list(data["SE.PRM.UNE"])
nomterritoire2 = []
primaire2 = []
secondaire2 = []
nonscolarise2 = []
for element in range(0,len(nomterritoire)):
    if np.isnan(primaire[element]) == False and np.isnan(secondaire[element]) == False and np.isnan(nonscolarise[element]) == False:
        nomterritoire2.append(nomterritoire[element])
        primaire2.append(primaire[element])
        secondaire2.append(secondaire[element])
        nonscolarise2.append(nonscolarise[element])
tableau = [nomterritoire2,primaire2,secondaire2,nonscolarise2]

# Création du tableau de contingence
# Contrairement à l'usage, vous ne devez pas créer de tableau croisé dynamique, puisque le fichier est déjà un tableau de contingence
dictionnaire = {}
for element in range(1, len(nomdescolonnes)):
    dictionnaire[nomdescolonnes[element]] = tableau[element]
# Correction : on donne la liste des territoires nettoyée (nomterritoire2) et pas la colonne complète,
# sinon les noms ne correspondent plus aux bonnes lignes après la suppression des NaN.
# Autre correction : on appelle la variable tableauContingence pour ne pas écraser la fonction tableauDeContingence
tableauContingence = tableauDeContingence(nomterritoire2, dictionnaire)
print(tableauContingence)

# Question 1
print("Question 1")
# Calculer les marges
margesColonnes = [int(x) for x in sommeDesColonnes(tableauContingence)]
margesLignes = [int(x) for x in sommeDesLignes(tableauContingence)]
print("Marges des colonnes :", margesColonnes)
print("Marges des lignes :", margesLignes)

# Question 2
print("Question 2")
totalColonnes = sum(margesColonnes)
totalLignes = sum(margesLignes)
print("Total des marges des colonnes :", totalColonnes)
print("Total des marges des lignes :", totalLignes)
if totalColonnes == totalLignes:
    print("Les deux totaux sont identiques : le tableau de contingence est cohérent.")
else:
    print("Attention : les deux totaux sont différents.")

# Question 3
print("Question 3")
# Faire le test du chi2 avec les outils Scipy.stats
# H0 : les deux variables (territoire et niveau de scolarisation) sont indépendantes
khi2, pvalue, ddl, phi2 = testChi2(tableauContingence)
print("Khi-deux =", round(khi2, 2), "- degrés de liberté =", ddl, "- p-value =", pvalue)
if pvalue < 0.05:
    print("p-value < 0,05 : on rejette l'indépendance, il existe une liaison.")
else:
    print("p-value >= 0,05 : on ne peut pas rejeter l'indépendance, pas de liaison démontrée.")

# Question 4
print("Question 4")
# Calculer l'intensité de liaison phi2 de Pearson : phi² = khi-deux / effectif total
print("Phi² de Pearson =", round(phi2, 4))
# Le V de Cramér ramène phi² entre 0 et 1 : V = racine(phi² / min(lignes - 1, colonnes - 1))
lignes, colonnes = tableauContingence.shape
vcramer = np.sqrt(phi2 / min(lignes - 1, colonnes - 1))
print("V de Cramér =", round(vcramer, 4))

# Question bonus
print("Question bonus")

# Bonus 1 : ANOVA sur les 100 échantillons
# H0 : les moyennes des trois opinions sont égales
print("--- ANOVA ---")
echantillons = ouvrirUnFichier("./data/Echantillonnage-100-Echantillons.csv")
anova = scipy.stats.f_oneway(echantillons["Pour"], echantillons["Contre"], echantillons["Sans opinion"])
print("F =", round(anova.statistic, 2), "- p-value =", anova.pvalue)
print("Moyennes :", echantillons.mean().round(2).to_dict())

# Bonus 2 : A.F.C. (analyse factorielle des correspondances), calculée à la main avec numpy
print("--- A.F.C. ---")
N = tableauContingence.to_numpy(dtype=float)
P = N / N.sum()                         # fréquences
r = P.sum(axis=1)                       # poids des lignes (territoires)
c = P.sum(axis=0)                       # poids des colonnes (niveaux)
S = (P - np.outer(r, c)) / np.sqrt(np.outer(r, c))   # écarts à l'indépendance standardisés
U, valeurs_singulieres, Vt = np.linalg.svd(S, full_matrices=False)
valeurs_propres = valeurs_singulieres ** 2
inertie = valeurs_propres / valeurs_propres.sum() * 100
print("Inertie totale (= phi²) :", round(valeurs_propres.sum(), 4))
for k in range(0, 2):
    print("Axe", k + 1, ": valeur propre =", round(valeurs_propres[k], 4), "-", round(inertie[k], 2), "% de l'inertie")
# Coordonnées des colonnes et des lignes sur les deux axes
coord_colonnes = (Vt.T[:, 0:2] * valeurs_singulieres[0:2]) / np.sqrt(c)[:, None]
coord_lignes = (U[:, 0:2] * valeurs_singulieres[0:2]) / np.sqrt(r)[:, None]
print(pd.DataFrame(coord_colonnes, index=tableauContingence.columns, columns=["Axe 1", "Axe 2"]).round(3))
print(pd.DataFrame(coord_lignes, index=tableauContingence.index, columns=["Axe 1", "Axe 2"]).round(3).sort_values("Axe 1").to_string())

# Bonus 3 : comparaison des continents et du monde
print("--- Comparaison des continents ---")
comparaison = []
for nom in ["Afrique", "Amerique", "Asie", "Europe", "Oceanie", "Monde"]:
    tab = preparerTableau("./data/" + nom + "-Scolarisation.csv")
    k2, p, d, f2 = testChi2(tab)
    total = tab.to_numpy().sum()
    part_non_scolarises = tab["SE.PRM.UNE"].sum() / (tab["SE.PRM.ENRL"].sum() + tab["SE.PRM.UNE"].sum()) * 100
    comparaison.append([nom, len(tab), round(k2, 2), p, round(f2, 4), round(part_non_scolarises, 2)])
resultat = pd.DataFrame(comparaison, columns=["zone", "nb_territoires", "khi2", "p_value", "phi2", "part_non_scolarises_primaire_%"])
print(resultat.to_string())