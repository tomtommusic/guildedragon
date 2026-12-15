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
monHp .12 · monAtk 2 · monDb 1.5 · monCa 4 · bossHp 1.65 (−0.08 par rang) · spDiv 5 · salles 3 + rang/3 · camp 35 % PV ·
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

## À revoir / prochaines étapes
- Plafond au niveau 50, courbe d'XP qui s'accélère, capacités aux niveaux 15, 25 et 40.
- Forge / amélioration d'objets (dépense d'or), objets uniques pour les gardiens ordinaires.
- Écart entre classes : la simulation joue mal les capacités (ex. Rage) ; à améliorer avant de rééquilibrer les classes.
- Export / import de sauvegarde.
- Illustrations manquantes : squelette, orque, gnoll, ogre, golem, manticore, jeune dragon, Sombrécaille, Chevalier sans visage, Écho d'Aurvandel, cadavre (curio).
