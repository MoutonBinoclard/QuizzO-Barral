import math as mt
import matplotlib.pyplot as plt

def valeur_bitcoin(t):
    """
    Renvoie la valeur du bitcoin en euro en fonction du temps t en jours
    t = 0 correspond au 1er janvier 2025
    
    Info utile, le 1er octobre 2025, t = 273
    """
    return 3 * mt.sin(mt.pi * (t**1.3) / 273) + 10 + mt.exp(-t / 1000) * mt.cos(mt.pi * (0.5*t) / 5)

def tracer_graph_sur_duree(f, temps):
    """
    Renvoie une liste de temps valeurs de la fonction valeur_bitcoin
    """
    plt.plot([f(t) for t in range(temps)])
    
    # Et ici, voici les arguments ultra relou
    plt.title("Valeur du bitcoin")
    plt.xlabel("Temps (jours)")
    plt.ylabel("Valeur (euros)")
    plt.grid()
    plt.show()

def trouver_extremum_locals(f, debut, fin):
    liste_max = []
    liste_min = []
    for t in range(debut + 1, fin - 1): # on évite les bords
        if f(t-1) < f(t) and f(t) > f(t+1): # on a un maximum local
            liste_max.append((t, f(t))) # on stocke le moment ainsi que la valeur

        elif f(t-1) > f(t) and f(t) < f(t+1): # on a un minimum local
            liste_min.append((t, f(t)))

    return liste_max, liste_min

def fusion_list_max_list_min_chrono(list_max, list_min):
    # Fusionne et trie les extrémums
    extremums = sorted(
        [('max', t, v) for t, v in list_max] + [('min', t, v) for t, v in list_min],
        key=lambda x: x[1]
    )
    # Si le premier élément est un maximum, on l'enlève
    if extremums and extremums[0][0] == 'max':
        extremums = extremums[1:]
    return extremums

def trouver_multiplicateur_de_mise(liste_extremums):
    liste_multiplicateurs = []

    if liste_extremums[-1][0] == 'min': # On veut finir sur un max
        liste_extremums = liste_extremums[:-1]

    # Comme on commence par un min et on finit par un max, on est sûr d'avoir un nombre pair d'éléments

    for index in range(0, len(liste_extremums) - 1, 2):
        valeur_min_temp = liste_extremums[index][2]
        valeur_max_temp = liste_extremums[index + 1][2]
        liste_multiplicateurs.append(valeur_max_temp / valeur_min_temp)
    
    return liste_multiplicateurs
    
def benefice(mise, liste_multiplicateurs):
    total = mise
    for multiplicateur in liste_multiplicateurs:
        total *= multiplicateur
    return total - mise

def je_possede_des_thunes(temps, mise):
    list_max, list_min = trouver_extremum_locals(valeur_bitcoin, 0, temps)
    liste_extremums = fusion_list_max_list_min_chrono(list_max, list_min)
    liste_multiplicateurs = trouver_multiplicateur_de_mise(liste_extremums)
    return benefice(mise, liste_multiplicateurs)
