#coding:utf8

import numpy as np
import pandas as pd
import scipy
import scipy.stats
import matplotlib.pyplot as plt
import os

#https://docs.scipy.org/doc/scipy/reference/stats.html

dist_names = ['norm', 'beta', 'gamma', 'pareto', 't', 'lognorm', 'invgamma', 'invgauss',  'loggamma', 'alpha', 'chi', 'chi2', 'bradford', 'burr', 'burr12', 'cauchy', 'dweibull', 'erlang', 'expon', 'exponnorm', 'exponweib', 'exponpow', 'f', 'genpareto', 'gausshyper', 'gibrat', 'gompertz', 'gumbel_r', 'pareto', 'pearson3', 'powerlaw', 'triang', 'weibull_min', 'weibull_max', 'bernoulli', 'betabinom', 'betanbinom', 'binom', 'geom', 'hypergeom', 'logser', 'nbinom', 'poisson', 'poisson_binom', 'randint', 'zipf', 'zipfian']

print(dist_names)

# Dossier de sortie des images
os.makedirs("img", exist_ok=True)

# ---------------------------------------------------------------
# Fonctions d'affichage
# ---------------------------------------------------------------

def afficherDiscrete(titre, valeurs, probabilites, nomfichier):
    """Diagramme en bâtons d'une loi discrète, enregistré dans img/"""
    plt.figure()
    plt.bar(valeurs, probabilites, width=0.6)
    plt.title(titre)
    plt.xlabel("k")
    plt.ylabel("P(X = k)")
    plt.savefig("img/" + nomfichier + ".png")
    plt.close()
    print("Image créée : img/" + nomfichier + ".png")

def afficherContinue(titre, x, densite, nomfichier):
    """Courbe de densité d'une loi continue, enregistrée dans img/"""
    plt.figure()
    plt.plot(x, densite)
    plt.title(titre)
    plt.xlabel("x")
    plt.ylabel("densité f(x)")
    plt.savefig("img/" + nomfichier + ".png")
    plt.close()
    print("Image créée : img/" + nomfichier + ".png")

# ---------------------------------------------------------------
# Fonctions de calcul (Question 2)
# ---------------------------------------------------------------

def moyenneDiscrete(valeurs, probabilites):
    """Moyenne (espérance) d'une loi discrète : somme des k * P(X = k)"""
    moyenne = 0
    for i in range(0, len(valeurs)):
        moyenne += valeurs[i] * probabilites[i]
    return moyenne

def ecartTypeDiscrete(valeurs, probabilites):
    """Écart type d'une loi discrète : racine de la somme des (k - moyenne)² * P(X = k)"""
    moyenne = moyenneDiscrete(valeurs, probabilites)
    variance = 0
    for i in range(0, len(valeurs)):
        variance += (valeurs[i] - moyenne) ** 2 * probabilites[i]
    return np.sqrt(variance)

def moyenneEcartTypeScipy(loi):
    """Moyenne et écart type d'une loi de scipy.stats"""
    return loi.mean(), loi.std()

# ---------------------------------------------------------------
# Question 1
# ---------------------------------------------------------------
print("Question 1")

# ----- Lois discrètes -----

# Loi de Dirac : toute la probabilité est sur une seule valeur a (pas de méthode dans scipy)
a = 3
valeurs_dirac = np.arange(0, 7)
proba_dirac = []
for k in valeurs_dirac:
    if k == a:
        proba_dirac.append(1)
    else:
        proba_dirac.append(0)
afficherDiscrete("Loi de Dirac (a = 3)", valeurs_dirac, proba_dirac, "discrete-dirac")

# Loi uniforme discrète : chaque valeur de 1 à 6 a la même probabilité (un dé)
loi_uniforme_d = scipy.stats.randint(1, 7)
valeurs_uniforme_d = np.arange(1, 7)
proba_uniforme_d = loi_uniforme_d.pmf(valeurs_uniforme_d)
afficherDiscrete("Loi uniforme discrète (de 1 à 6)", valeurs_uniforme_d, proba_uniforme_d, "discrete-uniforme")

# Loi binomiale : nombre de succès sur n essais de probabilité p
n = 20
p = 0.3
loi_binomiale = scipy.stats.binom(n, p)
valeurs_binomiale = np.arange(0, n + 1)
proba_binomiale = loi_binomiale.pmf(valeurs_binomiale)
afficherDiscrete("Loi binomiale (n = 20, p = 0,3)", valeurs_binomiale, proba_binomiale, "discrete-binomiale")

# Loi de Poisson : nombre d'événements rares, de paramètre lambda
lam = 4
loi_poisson = scipy.stats.poisson(lam)
valeurs_poisson = np.arange(0, 16)
proba_poisson = loi_poisson.pmf(valeurs_poisson)
afficherDiscrete("Loi de Poisson (lambda = 4)", valeurs_poisson, proba_poisson, "discrete-poisson")

# Loi de Zipf-Mandelbrot : P(X = k) proportionnelle à 1 / (k + q)^s, pour k de 1 à N
# (pas de méthode dans scipy, on la calcule à la main)
N = 20
q = 2.7
s = 1.2
valeurs_zipf = np.arange(1, N + 1)
poids_zipf = []
for k in valeurs_zipf:
    poids_zipf.append(1 / (k + q) ** s)
total = sum(poids_zipf)
proba_zipf = []
for poids in poids_zipf:
    proba_zipf.append(poids / total)
afficherDiscrete("Loi de Zipf-Mandelbrot (N = 20, q = 2,7, s = 1,2)", valeurs_zipf, proba_zipf, "discrete-zipf-mandelbrot")

# ----- Lois continues -----

# "Loi de Poisson" continue : la loi de Poisson est discrète par nature.
# Sa version continue est la loi exponentielle : la durée entre deux événements d'un processus de Poisson.
loi_exponentielle = scipy.stats.expon(scale=1 / lam)
x = np.linspace(0, 2, 500)
afficherContinue("Loi exponentielle (processus de Poisson, lambda = 4)", x, loi_exponentielle.pdf(x), "continue-poisson-exponentielle")

# Loi normale : la courbe en cloche, de moyenne mu et d'écart type sigma
mu = 0
sigma = 1
loi_normale = scipy.stats.norm(mu, sigma)
x = np.linspace(-4, 4, 500)
afficherContinue("Loi normale (mu = 0, sigma = 1)", x, loi_normale.pdf(x), "continue-normale")

# Loi log-normale : le logarithme de X suit une loi normale
loi_lognormale = scipy.stats.lognorm(s=0.5, scale=np.exp(0))
x = np.linspace(0.01, 5, 500)
afficherContinue("Loi log-normale (sigma = 0,5, mu = 0)", x, loi_lognormale.pdf(x), "continue-log-normale")

# Loi uniforme continue : densité constante entre a et b
loi_uniforme_c = scipy.stats.uniform(loc=0, scale=10)
x = np.linspace(-2, 12, 500)
afficherContinue("Loi uniforme continue (entre 0 et 10)", x, loi_uniforme_c.pdf(x), "continue-uniforme")

# Loi du khi-deux à k degrés de liberté
ddl = 4
loi_chi2 = scipy.stats.chi2(ddl)
x = np.linspace(0, 20, 500)
afficherContinue("Loi du khi-deux (4 degrés de liberté)", x, loi_chi2.pdf(x), "continue-chi2")

# Loi de Pareto : très forte asymétrie, peu de grandes valeurs (paramètre de forme b)
b = 3
loi_pareto = scipy.stats.pareto(b)
x = np.linspace(1, 6, 500)
afficherContinue("Loi de Pareto (b = 3)", x, loi_pareto.pdf(x), "continue-pareto")

# ---------------------------------------------------------------
# Question 2
# ---------------------------------------------------------------
print("Question 2")

resultats = []

# Lois discrètes : calcul avec nos propres fonctions
resultats.append(["Dirac", moyenneDiscrete(valeurs_dirac, proba_dirac), ecartTypeDiscrete(valeurs_dirac, proba_dirac)])
resultats.append(["Uniforme discrète", moyenneDiscrete(valeurs_uniforme_d, proba_uniforme_d), ecartTypeDiscrete(valeurs_uniforme_d, proba_uniforme_d)])
resultats.append(["Binomiale", moyenneDiscrete(valeurs_binomiale, proba_binomiale), ecartTypeDiscrete(valeurs_binomiale, proba_binomiale)])
resultats.append(["Poisson", moyenneDiscrete(valeurs_poisson, proba_poisson), ecartTypeDiscrete(valeurs_poisson, proba_poisson)])
resultats.append(["Zipf-Mandelbrot", moyenneDiscrete(valeurs_zipf, proba_zipf), ecartTypeDiscrete(valeurs_zipf, proba_zipf)])

# Lois continues : calcul avec les méthodes de scipy
resultats.append(["Exponentielle (Poisson continue)"] + list(moyenneEcartTypeScipy(loi_exponentielle)))
resultats.append(["Normale"] + list(moyenneEcartTypeScipy(loi_normale)))
resultats.append(["Log-normale"] + list(moyenneEcartTypeScipy(loi_lognormale)))
resultats.append(["Uniforme continue"] + list(moyenneEcartTypeScipy(loi_uniforme_c)))
resultats.append(["Khi-deux"] + list(moyenneEcartTypeScipy(loi_chi2)))
resultats.append(["Pareto"] + list(moyenneEcartTypeScipy(loi_pareto)))

tableau = pd.DataFrame(resultats, columns=["loi", "moyenne", "ecart_type"])
tableau["moyenne"] = tableau["moyenne"].astype(float).round(2)
tableau["ecart_type"] = tableau["ecart_type"].astype(float).round(2)
print(tableau.to_string())

# Vérification avec les formules théoriques (pour le rapport) :
# binomiale : moyenne = n*p = 6 ; écart type = racine(n*p*(1-p)) = 2,05
# Poisson   : moyenne = lambda = 4 ; écart type = racine(lambda) = 2
# uniforme discrète (1 à 6) : moyenne = 3,5 ; écart type = 1,71