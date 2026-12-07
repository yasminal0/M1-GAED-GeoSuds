#coding:utf8

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy
import scipy.stats
import math
import os

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding='utf-8') as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

def conversionLog(liste):
    log = []
    for element in liste:
        log.append(math.log(element))
    return log

def ordreDecroissant(liste):
    liste.sort(reverse = True)
    return liste

def ordrePopulation(pop, etat):
    ordrepop = []
    for element in range(0, len(pop)):
        if np.isnan(pop[element]) == False:
            ordrepop.append([float(pop[element]), etat[element]])
    ordrepop = ordreDecroissant(ordrepop)
    for element in range(0, len(ordrepop)):
        ordrepop[element] = [element + 1, ordrepop[element][1]]
    return ordrepop

def classementPays(ordre1, ordre2):
    classement = []
    if len(ordre1) <= len(ordre2):
        for element1 in range(0, len(ordre2) - 1):
            for element2 in range(0, len(ordre1) - 1):
                if ordre2[element1][1] == ordre1[element2][1]:
                    classement.append([ordre1[element2][0], ordre2[element1][0], ordre1[element2][1]])
    else:
        for element1 in range(0, len(ordre1) - 1):
            for element2 in range(0, len(ordre2) - 1):
                if ordre2[element2][1] == ordre1[element1][1]:
                    classement.append([ordre1[element1][0], ordre2[element2][0], ordre1[element][1]])
    return classement

# Question 2
print("Question 2")

# "year" : année
# "origin_id" : code ISO du territoire d'origine
# "export_val" : exportations en USD
# "import_val" : importations en USD
# "export_ton" : exportations en tonnes
# "import_ton" : importations en tonnes
afrique = ouvrirUnFichier("./data/Afrique-Total-2024.csv")
print(afrique)

# Question 3
print("Question 3")
# On isole les 4 colonnes et on les coupe en deux : les 28 premières valeurs et les 27 dernières
colonnes = ["export_val", "import_val", "export_ton", "import_ton"]
premieres = []
dernieres = []
for colonne in colonnes:
    valeurs = list(afrique[colonne])
    premieres.append(valeurs[0:28])
    dernieres.append(valeurs[28:])
    print(colonne, ":", len(valeurs[0:28]), "premières valeurs et", len(valeurs[28:]), "dernières valeurs")

# Question 4
print("Question 4")
# On classe les 28 premières valeurs de chaque colonne de la plus grande à la plus petite
for i in range(0, len(colonnes)):
    premieres[i] = ordreDecroissant(premieres[i])
    print(colonnes[i], ":", premieres[i])

# Question 5
print("Question 5")
# Loi rang-taille : en abscisse le rang (1, 2, 3...), en ordonnée la valeur
os.makedirs("img", exist_ok=True)
rangs = list(range(1, 29))
for i in range(0, len(colonnes)):
    plt.figure()
    plt.plot(rangs, premieres[i], marker="o")
    plt.title("Loi rang-taille : " + colonnes[i] + " (28 premiers territoires)")
    plt.xlabel("Rang")
    plt.ylabel(colonnes[i])
    plt.savefig("img/rang-taille-" + colonnes[i] + ".png")
    plt.close()
    print("Image créée : img/rang-taille-" + colonnes[i] + ".png")

# Question 6
print("Question 6")
# En passant les deux axes en logarithme, la loi rang-taille devient (presque) une droite
log_rangs = conversionLog(rangs)
for i in range(0, len(colonnes)):
    log_valeurs = conversionLog(premieres[i])
    plt.figure()
    plt.plot(log_rangs, log_valeurs, marker="o")
    plt.title("Loi rang-taille (log-log) : " + colonnes[i])
    plt.xlabel("log(rang)")
    plt.ylabel("log(" + colonnes[i] + ")")
    plt.savefig("img/rang-taille-log-" + colonnes[i] + ".png")
    plt.close()
    print("Image créée : img/rang-taille-log-" + colonnes[i] + ".png")

# Question 7
print("Question 7")
# Mettre ici votre réponse argumentée
# Non, un test sur les rangs n'a pas de sens ici. Les tests sur les rangs (Spearman, Kendall)
# comparent DEUX classements des mêmes individus. Ici, on n'a qu'un seul classement : le rang
# est calculé à partir de la valeur elle-même, donc rang et valeur sont parfaitement liés
# par construction (le coefficient vaudrait toujours -1). Pour faire un test sur les rangs,
# il faudrait comparer deux classements différents, par exemple celui des exportations et celui
# des importations (c'est le bonus), ou la population et la densité (questions 8 à 14).

# Question 9
print("Question 9")
monde = ouvrirUnFichier("./data/Le-Monde-HS-Etats-du-monde-2007-2026.csv")
print(monde)

# Question 10
print("Question 10")
etats = list(monde["État"])
pop2007 = list(monde["Pop 2007"])
pop2026 = list(monde["Pop 2026"])
densite2007 = list(monde["Densité 2007"])
densite2026 = list(monde["Densité 2026"])

# Question 11
print("Question 11")
# ordrePopulation enlève les valeurs manquantes (NaN) et renvoie [rang, État] du plus grand au plus petit
ordre_pop2007 = ordrePopulation(pop2007, etats)
ordre_pop2026 = ordrePopulation(pop2026, etats)
ordre_densite2007 = ordrePopulation(densite2007, etats)
ordre_densite2026 = ordrePopulation(densite2026, etats)
print("Les 5 premiers en population 2007 :", ordre_pop2007[0:5])
print("Les 5 premiers en population 2026 :", ordre_pop2026[0:5])
print("Les 5 premiers en densité 2007 :", ordre_densite2007[0:5])
print("Les 5 premiers en densité 2026 :", ordre_densite2026[0:5])

# Question 12
print("Question 12")
# On compare le classement en population et le classement en densité, pour chaque année
# classementPays renvoie [rang population, rang densité, État] ; sort() classe selon le rang en population
classement2007 = classementPays(ordre_pop2007, ordre_densite2007)
classement2007.sort()
classement2026 = classementPays(ordre_pop2026, ordre_densite2026)
classement2026.sort()
print("2007 (10 premiers) :", classement2007[0:10])
print("2026 (10 premiers) :", classement2026[0:10])

# Question 13
print("Question 13")
# On isole les deux colonnes de rangs dans deux listes différentes avec une boucle
rang_pop2007 = []
rang_densite2007 = []
for element in classement2007:
    rang_pop2007.append(element[0])
    rang_densite2007.append(element[1])

rang_pop2026 = []
rang_densite2026 = []
for element in classement2026:
    rang_pop2026.append(element[0])
    rang_densite2026.append(element[1])
print("Nombre d'États comparés : 2007 =", len(rang_pop2007), "- 2026 =", len(rang_pop2026))

# Question 14
print("Question 14")
# Spearman : corrélation des rangs ; Kendall : concordance des rangs (de -1 à 1)
# p-value < 0,05 : le lien entre les deux classements est significatif
spearman2007 = scipy.stats.spearmanr(rang_pop2007, rang_densite2007)
kendall2007 = scipy.stats.kendalltau(rang_pop2007, rang_densite2007)
spearman2026 = scipy.stats.spearmanr(rang_pop2026, rang_densite2026)
kendall2026 = scipy.stats.kendalltau(rang_pop2026, rang_densite2026)
print("2007 : Spearman =", round(spearman2007.statistic, 4), "(p =", round(spearman2007.pvalue, 4), ")",
      "- Kendall =", round(kendall2007.statistic, 4), "(p =", round(kendall2007.pvalue, 4), ")")
print("2026 : Spearman =", round(spearman2026.statistic, 4), "(p =", round(spearman2026.pvalue, 4), ")",
      "- Kendall =", round(kendall2026.statistic, 4), "(p =", round(kendall2026.pvalue, 4), ")")

# Question Bonus
print("Question Bonus")

# Fonction factorisée : à partir de deux classements [rang, nom], elle renvoie Spearman et Kendall
def analyseDesRangs(ordre1, ordre2):
    """Compare deux classements : renvoie (spearman, p_spearman, kendall, p_kendall, nb_individus)"""
    classement = classementPays(ordre1, ordre2)
    classement.sort()
    rangs1 = []
    rangs2 = []
    for element in classement:
        rangs1.append(element[0])
        rangs2.append(element[1])
    spearman = scipy.stats.spearmanr(rangs1, rangs2)
    kendall = scipy.stats.kendalltau(rangs1, rangs2)
    return spearman.statistic, spearman.pvalue, kendall.statistic, kendall.pvalue, len(rangs1)

# --- Exportations et importations, choix 1 : lois rang-taille des 27 dernières valeurs et de toutes les valeurs ---
for i in range(0, len(colonnes)):
    dernieres_triees = ordreDecroissant(dernieres[i])
    toutes_triees = ordreDecroissant(list(afrique[colonnes[i]]))
    plt.figure()
    plt.plot(conversionLog(list(range(1, len(dernieres_triees) + 1))), conversionLog(dernieres_triees), marker="o", label="27 dernières valeurs")
    plt.plot(conversionLog(list(range(1, len(toutes_triees) + 1))), conversionLog(toutes_triees), marker="o", label="Toutes les valeurs (55)")
    plt.plot(conversionLog(rangs), conversionLog(premieres[i]), marker="o", label="28 premières valeurs")
    plt.title("Loi rang-taille (log-log) : " + colonnes[i])
    plt.xlabel("log(rang)")
    plt.ylabel("log(" + colonnes[i] + ")")
    plt.legend()
    plt.savefig("img/bonus-rang-taille-" + colonnes[i] + ".png")
    plt.close()
    print("Image créée : img/bonus-rang-taille-" + colonnes[i] + ".png")
# Conclusion : les trois courbes n'ont pas la même pente. La loi rang-taille n'est donc pas
# une droite parfaite sur toutes les valeurs : elle dépend du sous-ensemble de territoires choisi,
# et les petits territoires (en bas du classement) s'écartent de la droite.

# --- Exportations et importations, choix 2 : comparaison des classements avec Spearman et Kendall ---
codes = list(afrique["origin_id"])
for unite in [["export_val", "import_val"], ["export_ton", "import_ton"]]:
    ordre_export = ordrePopulation(list(afrique[unite[0]]), codes)
    ordre_import = ordrePopulation(list(afrique[unite[1]]), codes)
    sp, psp, kd, pkd, nb = analyseDesRangs(ordre_export, ordre_import)
    print("Classement", unite[0], "contre", unite[1], ": Spearman =", round(sp, 4), "(p =", round(psp, 6), ")",
          "- Kendall =", round(kd, 4), "(p =", round(pkd, 6), ") sur", nb, "territoires")

# --- Population mondiale, 1 : la fonction analyseDesRangs factorise le code des questions 12 à 14 ---
sp, psp, kd, pkd, nb = analyseDesRangs(ordre_pop2007, ordre_densite2007)
print("Vérification avec la fonction factorisée (2007) : Spearman =", round(sp, 4), "- Kendall =", round(kd, 4))

# --- Population mondiale, 2 : concordance de tous les classements annuels de 2007 à 2026 ---
# On garde les États qui ont une population pour toutes les années.
annees = list(range(2007, 2027))
colonnes_pop = ["Pop " + str(a) for a in annees]
complets = monde.dropna(subset=colonnes_pop)
print("États présents de 2007 à 2026 :", len(complets))

# Rangs de chaque État pour chaque année (rang 1 = le plus peuplé)
matrice_rangs = []
for colonne in colonnes_pop:
    matrice_rangs.append(scipy.stats.rankdata(-complets[colonne]))
matrice_rangs = np.array(matrice_rangs)        # une ligne par année, une colonne par État

# Coefficient de concordance W de Kendall : 1 = classements identiques, 0 = aucune concordance
m = len(annees)                                 # nombre de classements
n = len(complets)                               # nombre d'États
somme_rangs = matrice_rangs.sum(axis=0)
S = ((somme_rangs - somme_rangs.mean()) ** 2).sum()
W = 12 * S / (m ** 2 * (n ** 3 - n))
khi2_W = m * (n - 1) * W
p_W = scipy.stats.chi2.sf(khi2_W, n - 1)
print("W de Kendall (2007-2026) =", round(W, 4), "- khi-deux =", round(khi2_W, 2), "- p-value =", p_W)

# Kendall entre chaque année et l'année suivante
evolution = []
for k in range(0, m - 1):
    tau = scipy.stats.kendalltau(matrice_rangs[k], matrice_rangs[k + 1]).statistic
    evolution.append([str(annees[k]) + "-" + str(annees[k + 1]), round(tau, 4)])
print(pd.DataFrame(evolution, columns=["annees", "kendall"]).to_string())
