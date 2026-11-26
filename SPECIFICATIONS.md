# GreenDeals — Dossier de marquage magnétique véhicule (Mercedes Citan)

## Contenu du dossier

| Fichier | Zone | Format final | Fichier avec fond perdu |
|---|---|---|---|
| **`maquettes_pdf/1_flanc_gauche_100x43cm.pdf`** | Flanc gauche | 100 × 43 cm | 1006 × 436 mm |
| **`maquettes_pdf/2_flanc_droit_88x45cm.pdf`** | Flanc droit | 88 × 45 cm | 886 × 456 mm |
| **`maquettes_pdf/3_porte_arriere_gauche_65x40cm.pdf`** | Porte arrière gauche | 65 × 40 cm | 656 × 406 mm |
| **`maquettes_pdf/4_porte_arriere_droite_30x40cm.pdf`** | Porte arrière droite | 30 × 40 cm | 306 × 406 mm |
| `maquettes_finales/*.png` | Les mêmes visuels en PNG 300 DPI (repli image) | — | idem |
| `apercus/final_*.png` + `apercus/cmp/*.png` | Aperçus et comparaisons original / reconstruit | — | — |
| `rebuild.py` | Script de génération (reproductible) | — | — |

## ⭐ Fichiers à envoyer à l'imprimeur : le dossier `maquettes_pdf/`

Les 4 **PDF** reproduisent **exactement les visuels choisis par GreenDeals** (fournis en amont), remis au format exact demandé par l'imprimeur :

- **Taille exacte à l'échelle 1:1** avec **3 mm de fond perdu inclus** sur les quatre bords (vérifié au millimètre : 1006×436, 886×456, 656×406, 306×406 mm).
- **Rendu 300 DPI à l'échelle 1:1** (reconstruit, pas simplement agrandi).
- **QR code régénéré en haute résolution** sur les 3 visuels qui en contiennent un : il pointe vers `https://wa.me/message/N5IALPFG43I4M1`. **Contrôle qualité effectué : le QR a été scanné avec succès directement sur chacun des fichiers d'impression finaux** (flanc gauche, flanc droit, porte droite). Le visuel « porte arrière gauche » ne contient pas de QR (téléphone + site web uniquement), conforme à l'original.
- Couleurs en **RVB** : le service PAO de l'imprimeur effectue la conversion CMJN avec son profil ICC (pratique standard des imprimeurs en ligne — envoyez tels quels, ils valideront ou vous demanderont une conversion s'ils la gèrent différemment).
- Les **PNG 300 DPI** du dossier `maquettes_finales/` sont le repli si l'imprimeur préfère une image.

> ⚠️ **Important — qualité des illustrations décoratives** : dans les PDF fournis au départ, les illustrations (fleurs, feuillages, olives) étaient embarquées en ~50 DPI. Elles ont été extraites puis agrandies avec renforcement de netteté : le rendu est net à distance de lecture sur un véhicule, mais reste en deçà du 300 DPI idéal pour ces seuls éléments décoratifs (textes et QR sont eux parfaitement nets). Pour une qualité parfaite à 100 %, réexportez les visuels depuis Canva en choisissant « PDF Print » (ou fournissez les illustrations d'origine en haute résolution) — les fichiers finaux seraient alors régénérés à l'identique en quelques minutes.

> ⚠️ Les PDF d'origine (~50 DPI, sans fond perdu, dimensions non conformes) ne doivent **pas** être envoyés tels quels à l'imprimeur.

## Design (visuels fournis par GreenDeals)

**2 plaques distinctes pour les portes arrière** (65 × 40 et 30 × 40) : bords finis par l'imprimeur, pas de décollement, alignement propre malgré l'espace entre les battants.

- **Flanc gauche (100 × 43)** et **flanc droit (88 × 45)** : logo GreenDeals, bandeau vert « Végétaux à prix négociés », ligne courbe orange, « Création & entretien de jardins », **QR 10 cm** avec cadre noir à droite, bandeau vert foncé en bas (olives, téléphone, greendeals.fr, « Contactez-moi sur WhatsApp »), illustrations fleurs/feuillages en haut, cadre vert.
- **Porte arrière gauche (65 × 40)** : logo feuille + GreenDeals, bandeau « Végétaux à prix négociés », « Création & entretien de jardins », séparateur feuille, téléphone en encadré vert, greendeals.fr, illustrations en coins bas.
- **Porte arrière droite (30 × 40)** : cadre photo à coins verts, **QR 16,5 cm** (scannable à plusieurs mètres) avec logo WhatsApp, bandeau « Contactez-moi sur WhatsApp », feuillages tropicaux en bas.

Palette (prélevée sur vos visuels) : vert bandeau #4A6430, vert foncé #003C23, vert clair #3F9A3C, orange #D87F18.

## Spécifications Fac Imprimeur (guide PAO)

| Paramètre | Valeur |
|---|---|
| Format fichier | PDF haute définition (ou TIFF/PNG/JPEG 300 DPI acceptés pour les magnets) |
| Résolution | 300 DPI à l'échelle 1:1 |
| Colorimétrie | CMJN (les fichiers fournis sont en RVB : demandez la conversion par leur service PAO, ou convertissez avant envoi) |
| Fond perdu | 3 mm de chaque côté (déjà intégré dans les fichiers) |
| Marge de sécurité | 5 mm à l'intérieur des bords (respectée dans la maquette) |
| Encrage total | ≤ 300 % (couleurs retenues compatibles) |

## Points à vérifier avant commande

1. **Dimension maximale des plaques aimantées** chez Fac Imprimeur : les flancs de 100 cm peuvent dépasser le format standard de certaines productions magnétiques. Confirmez-leur les 4 formats ; si le 100 × 43 n'est pas produisible, solution de repli : plaque en 2 segments sur le flanc, ou adhésif micro-perforé.
2. **Position réelle sur le Citan** : les zones doivent éviter les rainures/moulures de tôle et les poignées de portes ; faites valider le gabarit par l'imprimeur (plaques à coins arrondis recommandé, rayon 5–10 mm, pour éviter le décollement des angles).
3. **Numéro de téléphone** : les fichiers affichent `07 44 85 84 80` — vérifiez qu'il s'agit bien du bon numéro avant envoi en production.
4. **Pose** : surface propre et sèche, température > 10 °C.
5. **Entretien** : retirez les plaques une fois par semaine, nettoyez et séchez carrosserie et aimant (évite le collage durable sous chaleur/humidité).
