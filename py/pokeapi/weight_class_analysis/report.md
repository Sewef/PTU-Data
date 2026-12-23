# Analyse des Weight Class

Aucun Pokedex modifie. .min.json, inconnues et plages exclus ; fiches identiques dedupliquees entre versions. Les fandex sont analyses separement.

Les poids d'origine sont reconstitues via weights_changes.csv afin de tester la logique anterieure aux corrections PokeAPI.

| Hypothese | Ecarts avant correction | Ecarts apres correction |
|---|---:|---:|
| Livres sans arrondi, > | 7 / 1125 | 11 / 1125 |
| Livres arrondies au plus proche, > | 18 / 1125 | 22 / 1125 |
| Livres arrondies au plus proche, >= | 10 / 1125 | 14 / 1125 |
| Kilogrammes sans arrondi, >= | 10 / 1125 | 14 / 1125 |
| Kilogrammes tronques, > | 42 / 1125 | 46 / 1125 |

Les livres sans arrondi expliquent le mieux les donnees parmi ces hypotheses. Certaines variantes sont equivalentes ou indiscernables sur cet echantillon : ce resultat ne prouve pas l'algorithme d'origine.

Voir by_pokedex.csv pour les differences entre sources : notamment, la regle kg >= explique mieux le fichier 8g que la regle lbs >.

Des poids strictement identiques portent des classes differentes (voir conflicting_classes.csv). Aucune regle fondee uniquement sur le poids ne peut tout expliquer.

## Exceptions d'origine a la regle en livres sans arrondi

| Pokemon / forme | Poids d'origine | Classe presente | Classe predite |
|---|---|---:|---:|
| Toxel  | 24.3 lbs / 11 kg (Weight Class 2) | 2 | 1 |
| Drakloak  | 24.3 lbs / 11 kg (Weight Class 2) | 2 | 1 |
| Iron Bundle  | 24.3 lbs / 11.0 kg (Weight Class 2) | 2 | 1 |
| Ting-Lu  | 1542.6 lbs/699.7 kg (Weight Class 7) | 7 | 6 |
| Seadra  | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Croconaw  | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Cascoon  | 25.4 lbs. / 11.5 kg (Weight Class 1) | 1 | 2 |

Les poids corriges peuvent changer la classe attendue sans que la classe stockee ait ete modifiee. Les exceptions actuelles sont detaillees dans exceptions.csv.
