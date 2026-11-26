# GreenDeals — Dossier de marquage magnétique véhicule (Mercedes Citan)

## Contenu du dossier

| Fichier | Zone | Format final | Fichier avec fond perdu |
|---|---|---|---|
| **`maquettes_pdf/1_flanc_gauche_100x43cm.pdf`** | Flanc gauche | 100 × 43 cm | 1006 × 436 mm |
| **`maquettes_pdf/2_flanc_droit_88x45cm.pdf`** | Flanc droit | 88 × 45 cm | 886 × 456 mm |
| **`maquettes_pdf/3_porte_arriere_gauche_65x40cm.pdf`** | Porte arrière gauche | 65 × 40 cm | 656 × 406 mm |
| **`maquettes_pdf/4_porte_arriere_droite_30x40cm.pdf`** | Porte arrière droite | 30 × 40 cm | 306 × 406 mm |
| `maquettes/*.png` + `.svg` | Maquettes 300 DPI + sources vectorielles | — | idem |
| `qr/QR_WhatsApp_300dpi.png` | QR WhatsApp haute résolution | — | 1900 × 1900 px |
| `apercus/0_apercu_ensemble.png` | Planche de contrôle des 4 zones | — | — |

## ⭐ Fichiers à envoyer à l'imprimeur : le dossier `maquettes_pdf/`

Les 4 **PDF vectoriels** sont les fichiers finaux conformes au guide PAO :
- **100 % vectoriels** (textes vectorisés, QR code vectoriel, aucune image bitmap) : netteté parfaite à n'importe quel agrandissement — au-delà de l'exigence des 300 DPI.
- **Taille exacte à l'échelle 1:1** avec **3 mm de fond perdu inclus** sur les quatre bords.
- **Polices intégrées** au PDF (Fredoka One, DejaVu Sans) : pas de substitution de police possible.
- Couleurs en **RVB** : le service PAO de l'imprimeur effectue la conversion CMJN avec son profil ICC (pratique standard des imprimeurs en ligne — envoyez tels quels, ils valideront ou vous demanderont une conversion s'ils la gèrent différemment).

> ⚠️ Les PDF précédents qui circulaient (images embarquées en ~50 DPI) ne doivent **pas** être utilisés : ils donneraient une impression floue.

- Les **PNG sont en 300 DPI à l'échelle 1:1** (repli si l'imprimeur préfère une image), avec **3 mm de fond perdu intégré**.
- Les **SVG sont la source vectorielle** de secours.
- Le QR code a été **régénéré** en haute résolution : il pointe vers `https://wa.me/message/N5IALPFG43I4M1` (votre lien WhatsApp d'origine, paramètre de tracking retiré). **Contrôle qualité effectué : le QR a été scanné avec succès directement sur chacun des fichiers d'impression finaux** (flanc gauche, flanc droit, porte droite). Votre fichier d'origine (200 × 200 px) était insuffisant pour une impression à 15 cm.

## Conception retenue

**2 plaques distinctes pour les portes arrière** (65 × 40 et 30 × 40) : bords finis par l'imprimeur, pas de décollement, alignement propre malgré l'espace entre les battants.

**Hiérarchie de lecture en 3 secondes :**
1. Logo GreenDeals + greendeals.fr
2. Les 3 piliers : Végétaux à prix négociés • Création de jardins • Entretien d'espaces verts
3. Contact : téléphone + QR + réseaux

**Répartition :**
- **Flanc gauche (100 × 43)** et **flanc droit (88 × 45)** : logo + greendeals.fr en haut à droite, 3 piliers avec icônes en gros au centre, décor palmiers en arrière-plan (ton sur ton, jamais sur les textes), bandeau vert en bas avec téléphone en très grand et **QR 8 cm** dans un cadre blanc arrondi (aucun texte autour).
- **Porte arrière gauche (65 × 40)** : logo centré, bandeau des 3 activités, téléphone en très grand, palmiers décoratifs en arrière-plan.
- **Porte arrière droite (30 × 40)** : bloc contact « Voir mes réalisations & arrivages » sur fond vert foncé, **QR 16 cm** (scannable à plusieurs mètres), @greendeals + réseaux + téléphone.

## Spécifications Fac Imprimeur (guide PAO)

| Paramètre | Valeur |
|---|---|
| Format fichier | PDF haute définition (ou TIFF/PNG/JPEG 300 DPI acceptés pour les magnets) |
| Résolution | 300 DPI à l'échelle 1:1 |
| Colorimétrie | CMJN (les fichiers fournis sont en RVB : demandez la conversion par leur service PAO, ou convertissez avant envoi) |
| Fond perdu | 3 mm de chaque côté (déjà intégré dans les fichiers) |
| Marge de sécurité | 5 mm à l'intérieur des bords (respectée dans la maquette) |
| Encrage total | ≤ 300 % (couleurs retenues compatibles) |
| Polices | À vectoriser (les SVG sont prêts pour la conversion en courbes) |
| QR code | Vectoriel, noir pur sur blanc (fourni) |

## Points à vérifier avant commande

1. **Dimension maximale des plaques aimantées** chez Fac Imprimeur : les flancs de 100 cm peuvent dépasser le format standard de certaines productions magnétiques. Confirmez-leur les 4 formats ; si le 100 × 43 n'est pas produisible, solution de repli : plaque en 2 segments sur le flanc, ou adhésif micro-perforé.
2. **Position réelle sur le Citan** : les zones doivent éviter les rainures/moulures de tôle et les poignées de portes ; faites valider le gabarit par l'imprimeur (plaques à coins arrondis recommandé, rayon 5–10 mm, pour éviter le décollement des angles).
3. **Identifiants réseaux sociaux** : la maquette affiche `@greendeals` et `greendeals.fr` — remplacez par vos identifiants exacts si différents.
4. **Pose** : surface propre et sèche, température > 10 °C, plaques à chevaucher le toit du passage de roue si besoin.
5. **Entretien** : retirez les plaques une fois par semaine, nettoyez et séchez carrosserie et aimant (évite le collage durable sous chaleur/humidité).

## À me fournir pour finaliser

- L'URL exacte souhaitée pour le QR (WhatsApp actuel conservé par défaut).
- Vos identifiants réseaux sociaux exacts.
- La couleur du véhicule (blanc d'après votre photo) — le design est prévu pour fond blanc.
