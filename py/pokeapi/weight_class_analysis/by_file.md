# Weight Class : analyse fichier par fichier

Aucun Pokedex modifie. Les .min.json, poids inconnus et plages sont exclus. Chaque chemin est traite separement, y compris les fandex.

La regle est choisie sur les poids AVANT correction PokeAPI, puis testee sans changement sur les poids actuels. Parmi les hypotheses ex aequo, une regle simple est presentee : ce choix ne prouve pas la convention d'origine. Les autres hypotheses equivalentes sont dans file_summary.csv et file_hypotheses.csv.

| Fichier | Regle representative | Fiches analysees | Ecarts avant | Ecarts actuels |
|---|---|---:|---:|---:|
| community/pokedex_7g.json | lbs, sans arrondi, > | 114 | 0 | 0 |
| community/pokedex_8g.json | kg, sans arrondi, >= | 118 | 0 | 2 |
| community/pokedex_8g_hisui.json | lbs, sans arrondi, > | 27 | 0 | 0 |
| community/pokedex_9g.json | lbs, sans arrondi, > | 127 | 2 | 3 |
| community/pokedex_core.json | lbs, sans arrondi, > | 734 | 3 | 4 |
| core/pokedex_7g.json | lbs, sans arrondi, > | 114 | 0 | 0 |
| core/pokedex_8g.json | kg, sans arrondi, >= | 118 | 0 | 2 |
| core/pokedex_8g_hisui.json | lbs, sans arrondi, > | 27 | 0 | 0 |
| core/pokedex_core.json | lbs, sans arrondi, > | 734 | 3 | 3 |
| fandex/pokedex_insurgence.json | kg convertis en lbs, sans arrondi, > | 200 | 8 | 8 |
| fandex/pokedex_sage.json | kg, sans arrondi, >= | 231 | 4 | 4 |
| fandex/pokedex_slimerancher.json | lbs, sans arrondi, > | 104 | 3 | 3 |
| fandex/pokedex_uranium.json | lbs, arrondi proche, >= | 162 | 3 | 3 |
| fandex/pokedex_variant.json | kg, sans arrondi, > | 172 | 2 | 2 |
| homebrew/pokedex_7g.json | lbs, sans arrondi, > | 114 | 0 | 0 |
| homebrew/pokedex_8g.json | kg, sans arrondi, >= | 118 | 0 | 2 |
| homebrew/pokedex_8g_hisui.json | lbs, sans arrondi, > | 27 | 0 | 0 |
| homebrew/pokedex_9g.json | lbs, sans arrondi, > | 127 | 2 | 3 |
| homebrew/pokedex_core.json | lbs, sans arrondi, > | 734 | 3 | 3 |

## Exceptions actuelles selon la regle du fichier

### community/pokedex_8g.json

Regle representative : kg, sans arrondi, >=.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Dracovish | 474.0 lbs / 215 kg (Weight Class 5) | 5 | 6 |
| Zacian Crowned Sword Forme | 782.6 lbs / 355 kg (Weight Class 5) | 5 | 6 |

### community/pokedex_9g.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Iron Bundle | 24.3 lbs / 11.0 kg (Weight Class 2) | 2 | 1 |
| Ting-Lu | 1542.6 lbs/699.7 kg (Weight Class 7) | 7 | 6 |
| Terapagos | 14.3 lbs / 6.5 kg (Weight Class 2) | 2 | 1 |

### community/pokedex_core.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Seadra | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Croconaw | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Cascoon | 25.4 lbs. / 11.5 kg (Weight Class 1) | 1 | 2 |
| Bisharp | 154.3 lbs / 70 kg (Weight Class 5) | 5 | 4 |

### core/pokedex_8g.json

Regle representative : kg, sans arrondi, >=.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Dracovish | 474.0 lbs / 215 kg (Weight Class 5) | 5 | 6 |
| Zacian Crowned Sword Forme | 782.6 lbs / 355 kg (Weight Class 5) | 5 | 6 |

### core/pokedex_core.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Seadra | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Croconaw | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Cascoon | 25.4 lbs. / 11.5 kg (Weight Class 1) | 1 | 2 |

### fandex/pokedex_insurgence.json

Regle representative : kg convertis en lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Scraggy Delta | lbs / 11.8 kg (Weight Class 1) | 1 | 2 |
| Noibat Delta | 17.6 lbs / 8 kg (Weight Class 2) | 2 | 1 |
| Munchlax Delta | 231.5 lbs / 105 kg (Weight Class 4) | 4 | 5 |
| Graveler Delta | 231.5 lbs / 105 kg (Weight Class 1) | 1 | 5 |
| Nuzleaf Delta | 61.7 lbs / 28 kg (Weight Class 4) | 4 | 3 |
| Chandelure Delta | 75.6 lbs / 34.3 kg (Weight Class 2) | 2 | 3 |
| Meloetta Delta Mime | 14.3 lbs / 6.5 kg (Weight Class 6) | 6 | 1 |
| Meloetta Delta Magician | 14.3 lbs / 6.5 kg (Weight Class 6) | 6 | 1 |

### fandex/pokedex_sage.json

Regle representative : kg, sans arrondi, >=.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Artifish | 110.5 lbs / 50 kg (Weight Class 1) | 1 | 4 |
| Roygibiv | 67.4 lbs / 30.6 kg (Weight Class 4) | 4 | 3 |
| Eluchadon | 127.2 lbs / 57.7 kg (Weight Class 2) | 2 | 4 |
| Grolem | 210.5 lbs / 95.5 kg (Weight Class 1) | 1 | 4 |

### fandex/pokedex_slimerancher.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Quicksilver Slime | 165 lbs / 75 kg (Weight Class 3) | 3 | 4 |
| Glitch Slime | 88.9 lbs / 40.4 kg (Weight Class 4) | 4 | 3 |
| Gold Slime | 165 lbs / 75 kg (Weight Class 3) | 3 | 4 |

### fandex/pokedex_uranium.json

Regle representative : lbs, arrondi proche, >=.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Eletux | 40.8 lbs / 18.5 kg (Weight Class 3) | 3 | 2 |
| Felunge | 102.5 lbs / 46.5 kg (Weight Class 2) | 2 | 3 |
| Brainoar | 494.1 lbs / 224.6 kg (Weight Class 5) | 5 | 6 |

### fandex/pokedex_variant.json

Regle representative : kg, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Victreebel Forged | 136.8 lbs / 62 kg (Weight Class 5) | 5 | 4 |
| Hypno Nightmare | 166.7 lbs / 75.6 kg (Weight Class 7) | 7 | 4 |

### homebrew/pokedex_8g.json

Regle representative : kg, sans arrondi, >=.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Dracovish | 474.0 lbs / 215 kg (Weight Class 5) | 5 | 6 |
| Zacian Crowned Sword Forme | 782.6 lbs / 355 kg (Weight Class 5) | 5 | 6 |

### homebrew/pokedex_9g.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Iron Bundle | 24.3 lbs / 11.0 kg (Weight Class 2) | 2 | 1 |
| Ting-Lu | 1542.6 lbs/699.7 kg (Weight Class 7) | 7 | 6 |
| Terapagos | 14.3 lbs / 6.5 kg (Weight Class 2) | 2 | 1 |

### homebrew/pokedex_core.json

Regle representative : lbs, sans arrondi, >.

| Pokemon / forme | Poids | Classe presente | Classe predite |
|---|---|---:|---:|
| Seadra | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Croconaw | 55.1 lbs. / 25 kg (Weight Class 2) | 2 | 3 |
| Cascoon | 25.4 lbs. / 11.5 kg (Weight Class 1) | 1 | 2 |

