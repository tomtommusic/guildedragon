# La Guilde du Dragon

Jeu de rôle web en français, parti de **La Dragonnerie** (jeu québécois de 2002) et inspiré de **Solo Leveling** : brèches de rang E à S, Codex, quête quotidienne, Abîme sans fin.

Version en ligne : https://claude.ai/artifact/XNn4R6vbh6gmX4QeMqXqnU

## Jouer
Ouvrir `index.html` dans un navigateur. Les dossiers d'images et de musique doivent rester à côté.
La partie est sauvegardée dans le navigateur (`localStorage`, clé `dragonnerie-hommage-v1`), séparément pour chaque adresse.

## Contenu
| Chemin | Rôle |
|---|---|
| `index.html` | Le jeu complet (HTML, CSS et JavaScript dans un seul fichier) |
| `banner2.jpg`, `hero.jpg`, `chest.jpg` | Bannière, avatar de départ, vignette |
| `mon/` | Illustrations des ennemis et des boss |
| `cur/` | Illustrations des curios |
| `music/` | 6 trames Suno (usage non commercial) |
| `simulation/` | Outils d'équilibrage (Python + Node.js) |

## Simulations d'équilibre
```
cd simulation
python3 build.py          # extrait le moteur du jeu dans game.js
node sim2.js 40           # réussite des brèches, légendaires, écarts entre classes
node abyss.js '{}' 8      # étage atteint dans l'Abîme selon le niveau
```

## Réglages d'équilibre (objet `BAL` dans index.html)
monHp .14 · monAtk 2 · monDb 1.5 · monCa 4 · bossHp 1.65 (−0.08 par rang) · spDiv 5 · salles 3 + rang/3 · camp 35 % PV ·
abPer 2 · abBoss 1.4 · abMajor 2.0 · abSpread 2 · abXp .5 · abGold 1.5 · curios 20 % (brèches) · curios de l'Abîme 8 % (abFight 92) · butin unique 35 % (abUniq) · brèches scellées 3 % (PV ×2.9).

## Décisions prises
- Sauvegarde v2 (clé guilde-dragon-v2) : les anciens héros ont été remis à zéro.
- Genre du héros au choix (textes, race et classe accordés).
- Création : achat de points D&D 5e (27 points, scores 8 à 15 avant la race, 14 coûte 7 et 15 coûte 9) au lieu des dés.
- Caractéristiques : plafond 25 sans équipement ; tous les 4 niveaux, 2 points OU un don (12 dons). Plus de points à chaque niveau ni de points par la quête quotidienne.
- Équipement : 10 emplacements (arme, main secondaire, tête, torse, mains, pieds, cape, amulette, 2 anneaux), 6 raretés (Commun, Magique, Rare, Épique, Légendaire, Unique), affixes selon le niveau d'objet, 8 pouvoirs légendaires. Armure lourde : DEX limitée à +1.
- Abîme : téléportation au début de chaque tranche de 10 étages déjà ouverte ; chaque gardien majeur a 2 objets uniques formant une panoplie (bonus 2 pièces) ; 7 curios propres à l'Abîme, rares, sans doublon par descente.
- Courbe d'XP : combats par niveau ≈ 4 + niv + 0,06·niv² (≈ 165 brèches jusqu'au niv. 30, ≈ 590 jusqu'au niv. 50). Gardiens ×2,5. XP plafonnée à niv. héros + 3 ; −20 % par niveau quand l'ennemi a 2 niveaux ou plus de moins.
- Barbare : CA = meilleur entre l'armure et la CON (plus d'addition). Défense et sauvegarde ne se cumulent plus.
- Arène : pas d'XP. Frappe téméraire : +1d4, −1 CA pour un tour.
- Attaques spéciales des boss : alerte visible, mais sans conseil ni dégâts annoncés.
- Abîme : point de passage tous les 10 étages ; gardien tous les 5, gardien majeur tous les 10.
- Version mobile (≤ 700 px) : navigation en bas, combat empilé ; l'ordinateur reste inchangé.
- Sorts : les sorts de base des lanceurs (Projectiles magiques, Flamme sacrée, Moquerie cruelle, Trait nécrotique, Mot blessant, Fouet de lianes) sont des sorts mineurs gratuits, qui gagnent un dé aux niveaux 5, 11, 17 et 24.
- Capacités signature (Boule de feu, Tourbillon d'acier, Imposition des mains, Compagnon loup, Verbe de pouvoir, Plénitude du corps, Forme d'ours, Cri de guerre, Squelette serviteur et les capacités ultimes des talents) : 2 charges par repos (3 au niveau 15), rechargées au camp, à l'auberge (payant) ou à l'écurie. Monter de niveau ne les recharge pas.
- Défense ne rend plus d'énergie aux lanceurs de sorts.
- Compétences façon Diablo 2 pour les 12 classes (remplacent les arbres de talents) : 3 onglets × 5 compétences, 1 point par niveau dès le niveau 1, ouverture au niveau 1/6/12/18/24/30 si les prérequis ont 1 point, 10 rangs max et rang ≤ niveau − requis + 1, synergies (% par point) et maîtrises (% par type de dégâts : feu, sacré, ombre, nature, psy, arcane, arme). Habillage gothique (bannière, colonnes rouge/bleu/vert, panneau de détail, orbes PV et énergie). Réapprendre : 25 × niveau² or. Moteur générique : SPL (sort), SWG (attaque), HEAL, BUFF, DEB (malus), PET (familier), passifs.
- Sorts mineurs : (1 + rang/2 arrondi au-dessus)d8 + caractéristique. Rage du barbare : réduit aussi les dégâts reçus. Les morts-vivants résistent à l'ombre de 25 % (au lieu de 50 %).
- Mage : nouveau sort Rayon ardent (niv. 3) ; Sage : Mot blessant ; Druide : Fouet de lianes.
- Barrières de l'Abîme aux étages 13, 23, 33… (5 barrières en rotation) : 3 épreuves, d20 + caractéristique + maîtrise contre DD 12 + 0,27 × étage, 2 réussites requises ; 2 échecs = retour à la surface. Une barrière franchie reste ouverte pour ce héros.
- Design (maquettes de l'utilisateur) : combat en scène (décor flou tiré de l'illustration ennemie, « Tour N », VS, journal parchemin à icônes, boutons sombres à icônes) ; inventaire en lignes (icône, badge de rareté, niveau, bouton à icône).
- Combat : illustrations en grand format portrait, nom en surimpression, cible et danger soulignés. Pendant un combat, le menu permet de consulter, pas de lancer une autre activité.
- Bestiaire : 48 monstres (16 d'origine + 32 nouveaux, du niveau 1 au niveau 30), inspirés de D&D et du folklore. Chaque monstre a un trait de combat (venin, paralysie, drain de vie, meute, charge, attaques multiples, rage, insaisissable, carapace, intangible, antimagie, brasier, givre, scission, soigneur, chant, regard pétrifiant, toile, acide, maléfice, dévoreur d'énergie, terreur, rayons, engloutissement, chapardeur, coups écrasants), affiché sur sa carte avec une explication au survol. Résistances élémentaires : −50 % (jamais d'immunité totale). Les gardiens ne se divisent pas et régénèrent moins (5 %).
- Statistiques des nouveaux monstres calibrées par simulation (tools/genmon.js, tools/calibrate.js) pour menacer autant que les anciens monstres du même niveau ; monstres de niveau 16+ ensuite réduits (PV ×0,88, dégâts ×0,92) pour garder les taux de réussite des brèches.
- Rencontres : 30 % des groupes mélangent deux espèces ; 6 % des monstres sont « d'élite » (PV ×1,6, +1 CA, +1 attaque, +2 dégâts, XP et or ×2,5, objet garanti). Gardien de brèche tiré parmi les 3 monstres les plus forts du rang (plus toujours le même).
- Zones de chasse : 6 zones (ajout des Terres de cendre 16–24 et du Gouffre d'Aurvandel 22–30). Donjons légendaires enrichis.
- Curios de brèche : 15 (9 nouveaux : cocon, prisonnier, champignons, coffre luisant/mimique, nid, faille, feu de camp, stèle, Éveillée blessée), chaque choix a ses propres conséquences et certains mènent à un combat. Curios de l'Abîme : 10 (ajout du Chaudron froid, de la Bibliothèque engloutie, du Pacte de cendre).

## À revoir / prochaines étapes
- Plafond au niveau 50, courbe d'XP qui s'accélère, capacités aux niveaux 15, 25 et 40.
- Forge / amélioration d'objets (dépense d'or), objets uniques pour les gardiens ordinaires.
- Écart entre classes : la simulation joue mal les capacités (ex. Rage) ; à améliorer avant de rééquilibrer les classes.
- Export / import de sauvegarde.
- Plafond 50 : prévoir un 6e palier ou plus de rangs dans les arbres (49 points).
- Illustrations manquantes : cadavre (curio), les 9 nouveaux curios de brèche, et les 32 nouveaux monstres (Gobelin chaman utilise l'image du gobelin en attendant).
