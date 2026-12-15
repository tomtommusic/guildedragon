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
monHp .04 · monAtk 3 · monDb 2 · monCa 5 · bossHp 1.65 (−0.08 par rang) · spDiv 5 · salles 3 + rang/3 · camp 35 % PV ·
abPer 2 · abBoss 1.4 · abMajor 2.0 · abSpread 2 · abXp .5 · abGold 1.5 · curios 20 % · brèches scellées 3 % (PV ×2.9).

## Décisions prises
- Courbe d'XP : combats par niveau ≈ 4 + niv + 0,06·niv² (≈ 165 brèches jusqu'au niv. 30, ≈ 590 jusqu'au niv. 50). Gardiens ×2,5. XP plafonnée à niv. héros + 3 ; −20 % par niveau quand l'ennemi a 2 niveaux ou plus de moins.
- Barbare : CA = meilleur entre l'armure et la CON (plus d'addition). Défense et sauvegarde ne se cumulent plus.
- Arène : pas d'XP. Frappe téméraire : +1d4, −1 CA pour un tour.
- Attaques spéciales des boss : alerte visible, mais sans conseil ni dégâts annoncés.
- Abîme : point de passage tous les 10 étages ; gardien tous les 5, gardien majeur tous les 10.
- Version mobile (≤ 700 px) : navigation en bas, combat empilé ; l'ordinateur reste inchangé.

## À revoir / prochaines étapes
- Plafond au niveau 50, courbe d'XP qui s'accélère, capacités aux niveaux 15, 25 et 40.
- Fin de jeu axée sur l'équipement : affixes, pièces de classe, panoplies, forge.
- Boss uniques de l'Abîme, étages-énigmes, curios sans doublon.
- Écart entre classes : la simulation joue mal les capacités (ex. Rage) ; à améliorer avant de rééquilibrer les classes.
- Points de caractéristique : une seule stat peut monter à 30 (CA très élevée en fin de jeu) ; à revoir.
- Export / import de sauvegarde.
- Illustrations manquantes : squelette, orque, gnoll, ogre, golem, manticore, jeune dragon, Sombrécaille, Chevalier sans visage, Écho d'Aurvandel, cadavre (curio).
