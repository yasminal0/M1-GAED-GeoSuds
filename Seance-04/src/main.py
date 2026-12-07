#coding:utf8

import pandas as pd
import math
import scipy
import scipy.stats

# Par convention, on place les fonctions locales au début du code après les bibliothèques.
def ouvrirUnFichier(nom):
    with open(nom, "r", encoding="utf-8") as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

def intervalle(frequence, effectif, zc=1.96):
    """Intervalle [f - zc * racine(f(1-f)/n) ; f + zc * racine(f(1-f)/n)], arrondi à 4 décimales"""
    marge = zc * math.sqrt(frequence * (1 - frequence) / effectif)
    return [round(frequence - marge, 4), round(frequence + marge, 4)]

# Population mère : 852 "Pour", 911 "Contre", 422 "Sans opinion"
opinions = ["Pour", "Contre", "Sans opinion"]
population = [852, 911, 422]
total_population = sum(population)

# Question 1 : Théorie de l'échantillonnage (intervalles de fluctuation)
# L'échantillonnage se base sur la répétitivité.
print("Question 1")
print("Résultat sur le calcul d'un intervalle de fluctuation")

echantillons = ouvrirUnFichier("./data/Echantillonnage-100-Echantillons.csv")
print(echantillons)

# Moyenne de chaque colonne, arrondie à l'entier (un nombre de personnes est entier)
moyennes = []
for colonne in opinions:
    moyennes.append(round(echantillons[colonne].mean()))
print("Moyennes des 100 échantillons :", moyennes)

# Fréquences des échantillons (moyennes / somme des moyennes) et de la population mère
somme_moyennes = sum(moyennes)
frequences_echantillon = []
frequences_population = []
for i in range(0, len(opinions)):
    frequences_echantillon.append(round(moyennes[i] / somme_moyennes, 2))
    frequences_population.append(round(population[i] / total_population, 2))
print("Fréquences des échantillons :", frequences_echantillon)
print("Fréquences de la population mère :", frequences_population)

# Intervalle de fluctuation à 95 % (zc = 1,96), centré sur la fréquence de la population mère
# n = taille d'un échantillon (chaque ligne compte 1000 personnes)
n = int(echantillons.iloc[0].sum())
print("Taille d'un échantillon :", n)
for i in range(0, len(opinions)):
    p = population[i] / total_population
    fluctuation = intervalle(p, n)
    dedans = fluctuation[0] <= moyennes[i] / somme_moyennes <= fluctuation[1]
    print(opinions[i], ": intervalle de fluctuation =", fluctuation, "- fréquence observée dedans ?", dedans)

# Question 2 : Théorie de l'estimation (intervalles de confiance)
#L'estimation se base sur l'effectif.
print("Question 2")
print("Résultat sur le calcul d'un intervalle de confiance")

# Premier échantillon, converti en liste pour utiliser des fonctions natives
premier = list(echantillons.iloc[0])
effectif = sum(premier)
print("Premier échantillon :", premier, "- effectif :", effectif)

for i in range(0, len(opinions)):
    f = premier[i] / effectif
    confiance = intervalle(f, effectif)
    p = population[i] / total_population
    print(opinions[i], ": fréquence =", round(f, 2), "- intervalle de confiance =", confiance,
          "- valeur réelle", round(p, 4), "dedans ?", confiance[0] <= p <= confiance[1])

# Vérification sur les 100 lignes : combien d'intervalles de confiance contiennent la vraie valeur ?
for i in range(0, len(opinions)):
    p = population[i] / total_population
    compteur = 0
    for ligne in range(0, len(echantillons)):
        valeurs = list(echantillons.iloc[ligne])
        confiance = intervalle(valeurs[i] / sum(valeurs), sum(valeurs))
        if confiance[0] <= p <= confiance[1]:
            compteur += 1
    print(opinions[i], ":", compteur, "intervalles sur 100 contiennent la valeur réelle")

# Question 3 : Théorie de la décision (tests d'hypothèse)
# La décision se base sur la notion de risques alpha et bêta.
# Comme à la séance précédente, l'ensemble des tests se trouve au lien : https://docs.scipy.org/doc/scipy/reference/stats.html
print("Question 3")
print("Théorie de la décision")

# Test de Shapiro-Wilk : H0 = "la distribution suit une loi normale"
# Si p-value < 0,05, on rejette H0 (la distribution n'est pas normale)
for nom in ["Loi-normale-Test-1.csv", "Loi-normale-Test-2.csv"]:
    donnees = ouvrirUnFichier("./data/" + nom)["Test"]
    resultat = scipy.stats.shapiro(donnees)
    print(nom, ": W =", round(resultat.statistic, 4), "- p-value =", resultat.pvalue)
    print("   moyenne =", round(donnees.mean(), 2), "- médiane =", donnees.median(),
          "- asymétrie =", round(scipy.stats.skew(donnees), 2))

# Question bonus
print("Question bonus")
# La distribution non normale (Test-2) : on compare ses fréquences avec une loi de Zipf
donnees2 = ouvrirUnFichier("./data/Loi-normale-Test-2.csv")["Test"]
frequences = donnees2.value_counts(normalize=True).sort_index()
loi_zipf = scipy.stats.zipf(3.7)
comparaison = pd.DataFrame({"observee": frequences.round(4),
                            "zipf_s_3.7": [round(loi_zipf.pmf(k), 4) for k in frequences.index]})
print(comparaison)