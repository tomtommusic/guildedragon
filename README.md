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
- Modificateurs de brèche : chaque brèche tire 1 modificateur (2 dans 40 % des cas) parmi 10 (Brume épaisse, Monstres enragés, Horde, Nid d'élites, Filon de mana, Gardien colossal, Brèche affaiblie, Brèche paisible, Lune de sang, Courant arcanique), affichés sur la carte de la brèche.
- Fournitures d'expédition (Boutique) : torche, clé de squelette, herbes, eau bénite, antidote. Utilisables sur certains curios (réussite garantie, sans jet ; un objet inutile n'est pas consommé) et, pour certaines, en combat (torche : bloque la régénération ; eau bénite : brûle les morts-vivants ; antidote ; herbes).
- Énigmes de l'Abîme (Porte aux trois serrures, Horloge figée) : réponse libre au clavier, comparée à une liste de réponses acceptées (accents, articles et ponctuation ignorés). Deux essais par énigme.
- Bestiaire (onglet Lore et Codex) : 5 victoires révèlent les traits d'une espèce ; 25 victoires = étudiée, +2 % de dégâts contre elle ; famille entièrement étudiée = +3 % contre la famille (6 familles).
- Brèche rouge hebdomadaire : tranche de niveaux qui tourne chaque semaine (5–10, 10–15, 15–20, 20–25, 25–30), monstres au niveau maximum de la tranche, Monstres enragés + Horde, une salle de plus, gardien +30 % PV et +1 attaque, aucune fuite, une seule tentative par semaine. Récompense : objet légendaire, XP ×3, titre « Survivant de la brèche rouge ». Simulation : 0–25 % de réussite au bas de la tranche, 45–63 % au sommet.
- Parangon (après le niveau 30, à repousser au niveau 50 le jour où le plafond monte) : 1er point = 2 × l'XP d'un niveau 29→30 (≈ 1,5 M), +50 % par point. 4 voies plafonnées à 20 points : Puissance (+1 % dégâts), Vigueur (+5 PV), Garde (+1 CA / 4 points), Fortune (+3 % or).
- Grimbald, la mimique marchande : 4 % des salles de l'Abîme dès l'étage 3, une fois par descente. Vend 3 objets rares ou mieux (×3 leur valeur), des potions supérieures et des fournitures ; « paie en sang » (−40 % PV pour un objet épique ou mieux) ; on peut l'attaquer (élite très résistante) pour prendre tout son stock.
- Monstres uniques de chasse (1,5 % des chasses, un par zone) : Protecteur de la forêt, Gorgoth roi des Collines, Dame du Marais, Roc qui marche, Ignaroth le Phénix noir, Ombre d'Aurvandel. Niveau 45, 2600 PV, CA 27, attaque spéciale tous les 3 tours : presque impossibles même au niveau 40+. Fuite possible (DD 16). Victoire : objet légendaire et titre « Tueur de légendes ».

## À revoir / prochaines étapes
- Plafond au niveau 50, courbe d'XP qui s'accélère, capacités aux niveaux 15, 25 et 40.
- Forge / amélioration d'objets (dépense d'or), objets uniques pour les gardiens ordinaires.
- Écart entre classes : la simulation joue mal les capacités (ex. Rage) ; à améliorer avant de rééquilibrer les classes.
- Export / import de sauvegarde.
- Plafond 50 : prévoir un 6e palier ou plus de rangs dans les arbres (49 points).
- Illustrations manquantes : cadavre (curio), les 9 nouveaux curios de brèche, et les nouveaux monstres encore sans image (faits : gobelin chaman, araignée géante, chauve-souris géante, harpie, vase grise, cultiste du Dragon, hibours, basilic, panthère d'éclipse, spectre, mimique, minotaure, salamandre, ettin, élémentaire de feu, hydre, méduse, dévoreur d'esprit, géant du givre, fourmi-soldat, vampire, golem de fer, banshie, vrock, œil des profondeurs, dragon rouge adulte, liche ancienne, ver pourpre, horreur de l'Abîme, rakshasa, les six monstres uniques, pouding noir, chimère — reste : un ettin à deux têtes — aussi pour le curio Coffre luisant et Grimbald).

## 2026-12-17 — Plus de faux joueurs, nouvel inventaire, icône
- Les 36 faux profils (Aldric, Nyssa, etc.) sont retirés : plus de messages, de membres de guilde, de chroniques ou de rangs inventés. Les vieilles sauvegardes sont nettoyées au chargement (seuls tes propres messages restent).
- Arène : 5 « Gladiateurs de l'arène » (PNJ clairement identifiés) autour de ton niveau, renouvelés à chaque niveau. Toujours aucune XP en JcJ.
- Classements (héros et Abîme) : seulement ton héros, en attendant de vrais joueurs en ligne.
- Inventaire refait d'après la maquette : poupée d'équipement (silhouette), grille du sac, ceinture (potions et objets de curio), jauges PV, énergie et XP, fiche de l'objet choisi.
- Icône d'onglet et icône d'écran d'accueil : le blason du dragon (favicon.png, apple-touch-icon.png).

## 2026-12-17 (suite) — Bulles au survol, illustrations d'objets
- Inventaire : les infos d'un objet s'affichent au survol (souris), avec la comparaison pour les objets du sac. Un clic équipe, retire ou boit directement. Sur écran tactile, toucher ouvre la fiche comme avant.
- Illustrations d'objets prêtes à brancher : `it/<clé>.jpg`, liste dans `IIMG`. Clés et prompts Lumo dans PROMPTS_OBJETS.md. Sans image, l'icône reste.

## 2026-12-17 (suite) — Objets uniques à tous les niveaux
- 24 nouveaux uniques (UNQI) : 3 par tranche de 5 niveaux (1-5 … 26-30) + 1 arme unique par famille d'armes, trouvable à tout niveau.
- Très rares : 2 ‰ par butin, plus selon la qualité du butin (UNQ_PM : boss ≈ 4 ‰, coffres de brèche jusqu'à ≈ 14 ‰). Jamais un unique que tu possèdes déjà.
- Collection affichée dans l'inventaire (✦ x / 30 uniques, en comptant les 6 uniques de l'Abîme).

## 2026-12-17 (suite) — Premières illustrations d'objets
- 26 images branchées (it/) : les 20 images générales et les 6 uniques de l'Abîme (générées dans ChatGPT).
- Reste à illustrer : les 24 nouveaux uniques (lots 2 et 3 de PROMPTS_CHATGPT.md, sauf les 6 de l'Abîme déjà faits).
- Les cases affichent la rareté en étoiles (★ à ★★★★, ✦ pour unique), en plus de la couleur du cadre.

- 24 illustrations des nouveaux uniques ajoutées : les 50 objets ont maintenant leur image.

## 2026-12-17 (suite) — Comptes : connexion obligatoire, changement de compte
- Sur le site (GitHub Pages), le jeu demande de se connecter ou de créer un compte avant d'entrer. L'aperçu de Claude reste jouable sans compte (le serveur des comptes y est inaccessible). Pour tester la page de connexion ailleurs : ajouter ?gate=1 à l'adresse.
- La partie locale appartient à un compte (S._uid). Se déconnecter sauvegarde d'abord en ligne, puis vide l'appareil. Si la sauvegarde échoue, la déconnexion est annulée.
- Se connecter à un autre compte ne lui envoie plus jamais le héros du compte précédent.
- « Renoncer à ce héros » est aussi enregistré en ligne (avant, le héros revenait à la synchronisation suivante).

## 2026-12-17 (suite) — Portraits de race, illustrations de classe
- 18 portraits de race (por/r_<race>_<m|f>.jpg) : le portrait par défaut du héros suit sa race et son genre. Galerie dans Inventaire > Apparence pour en choisir un autre.
- 12 illustrations de classe (cls/c_<classe>.jpg) sur les cartes de création.
- r_humain_m/f, r_elfe_m/f, r_nain_m/f : versions temporaires découpées de la planche (basse résolution), à remplacer par des images pleine taille.
- 12 portraits de classe (por/p_<classe>.jpg, découpés de la planche, basse résolution) ajoutés à la galerie comme choix supplémentaires.
- Portraits importés : enregistrés en 600 × 800 au lieu de 300 × 400 (nets sur téléphone). Un portrait déjà importé redevient net avec Recadrer puis OK.

## 2026-12-18 — Forum réorganisé
- Liste des sujets en cartes (titre, nombre de réponses, dernier message), onglets Taverne / Salle de guilde, formulaire « Nouveau sujet » repliable.
- Forum : barre G / I / S (**gras**, *italique*, __souligné__), correcteur français (LanguageTool) avant publication, marque « ✒ Plume soignée » et titres de plume, portraits des auteurs.
- Quête du Codex : environ 2 jours sur 7, le duel est remplacé par un message roleplay de 30 mots sans faute au forum.

## 2026-12-18 — Le récit, acte I
- Nouveau moteur de récit (STORY) : actes, quêtes principales et secondaires, choix retenus (h.fl), journal (h.sq), énigmes à réponse tapée, tests, duels, étapes « va jouer » (butin de chasse, brèche à fermer avec délai, brèche légendaire à trouver).
- Acte I complet : 7 quêtes principales + 5 secondaires, et la wiverne en ouverture de l'acte II. Histoire complète : document « La Guilde du Dragon — L'histoire en trois actes ».
- Salle de la Guilde (débloquée par l'histoire) : fragments de mémoire du Codex et ce que la Guilde retient de tes choix.
- Les brèches légendaires (Caves, Crypte, Antre) ne sont plus listées : elles se cachent dans les brèches ordinaires (3 %, 50 à 70 % quand une quête donne la piste). Les brèches scellées ne sont plus signalées dans la liste.
- La page Quêtes ne montre que la quête en cours, les requêtes disponibles et le journal. Aucun niveau requis affiché.

## 2026-12-18 — Combats plus durs, chasses limitées
- Groupes plus rares (niveau 6+ : 2 monstres 23 %, 3 monstres 7 %, au lieu de 30 % et 15 %), mais chaque monstre d'un groupe garde plus de PV (75 % à deux, 60 % à trois, au lieu de 55 % et 40 %).
- Monstres +5 % de PV (BAL.monHpX), or des monstres −30 % (BAL.goldX).
- Chasses : 20 par jour (BAL.huntDay). Niveau des bêtes : 70 % autour du héros, 20 % n'importe où dans la zone, 10 % en haut de la zone.
- Simulation (bot, équipement moyen) : réussite des brèches −5 à −10 points selon le rang.

## 2026-12-18 — Guider le joueur, ramifications
- Les chasses demandées par une quête ne comptent pas dans la limite du jour (la zone ciblée reste ouverte tant que les objets ne sont pas trouvés).
- Indicateurs : pastille « ! » sur Quêtes / Brèches (menu et barre mobile), bandeau d'objectif en haut des pages, zone de chasse ciblée encadrée, bouton « Aller chasser » / « Aller aux brèches » sur l'accueil.
- Ramifications : « L'œil fermé » se règle par 3 chemins (quelqu'un qui s'y connaît → Nyssa, bibliothèque du Bureau, Main Grise → dette envers Mordecai) ; « Le roi des Caves » par 3 chemins (gobelin épargné, égouts, hasard des brèches), avec une piste plus ou moins bonne.

## 2026-12-18 — Actes II et III
- Toute l'histoire est jouable : 38 quêtes (21 principales, 17 secondaires), du niveau 1 au niveau 30, trois fins (libérer Aurvandel, resceller la prison, renouer le Pacte ; la troisième demande d'avoir épargné au moins deux « gardiens » ou trouvé la prophétie complète).
- Nouveaux mécanismes : trouver une brèche légendaire précise (la quête s'ouvre à l'entrée), atteindre un étage de l'Abîme (fragments de mémoire tous les 5 étages), boss de quête (Ysmaël, Maudrel, Sombrécaille), DD et combats qui dépendent des choix passés (alliés au combat final), objets uniques d'histoire (SUQ), épilogue selon le sort de chaque personnage.
- Forge de Hilda (débloquée par l'histoire) : renforcer un objet équipé jusqu'à +3 contre de l'or.
- Correction : une brèche légendaire avec piste de quête passe avant les autres au tirage.

## 2026-12-18 — La Brèche du Monde (titan commun)
- Un titan par semaine (4 titans en rotation), commun à tous les joueurs connectés. 3 assauts par jour, 8 tours par assaut, aucune pénalité de mort. Les dégâts vont dans un tableau partagé.
- Vie du titan : 12 000 + 6 000 par Éveillé qui l'a frappé cette semaine (WB.base, WB.per).
- Butin réclamé par chaque joueur, selon sa part des dégâts (XP, or, objet rare / épique ≥ 3 % / légendaire ≥ 10 %) ; demi-butin si le titan n'est pas tombé à la fin de la semaine. Titre « Fléau des titans » pour le premier du tableau.
- **À faire une seule fois** : coller supabase/breche_du_monde.sql dans Supabase (SQL Editor > New query > Run). Sans cette table, la carte affiche « pas encore ouverte ».
- Limite anti-triche côté serveur : 3 000 dégâts maximum par assaut et 3 assauts par jour (heure du Québec).

## 2026-12-18 — Boutiques et sac
- Boutique de Grimbald et marché en cartes illustrées ; comparaison repliable (« x ▲ mieux · y ▼ moins bien »).
- Charges des capacités signature affichées en clair en combat.
- Sac : cases carrées sur mobile (plus de chevauchement) ; filtre repliable par rareté et par emplacement.

## 2026-12-18 — Butin plus rare
- Un seul tirage d'objet par combat : 25 % (seul), 35 % (groupe), 45 % (monstres à butin), 60 % (élite), 100 % (boss).
- Rareté de base : commun 60 %, magique 27 %, rare 9 %, épique 2,8 %, légendaire 1,2 %.
- Le bonus de la source (groupe, élite, boss, curio) donne une chance de monter d'un seul cran (max 50 %) ; les boss garantissent au moins un objet magique.
- Nouvel affixe « Trouvaille +1 à 5 % » (amulette, anneau, cape) qui s'ajoute à cette chance.

## 2026-12-18 — Grimbald : tuer a un prix
- Grimbald se bat vraiment : ton niveau +3, PV ×3,5, acide, charge, vol d'or. Après 8 tours, il s'enfouit avec son stock et ton or.
- S'il meurt (h.grim) :
  - **Vermeille**, sa sœur, le remplace dans l'Abîme. Elle ne prend que du sang (PV selon la rareté). Chaque achat crée un **Reflet de sang** : une copie du héros qui attaque pendant les chasses et dans l'Abîme, ou fait des méfaits (or dépensé, potion volée).
  - **L'inspecteur Prunelle** (Guilde des Coffres) enquête : mentir (CHA), soudoyer (prix doublé à chaque fois), fuir (DEX), avouer (25 % de l'or), ou le tuer. 3 indices → contrat ; 6 visites sans 3 indices → affaire classée.
  - **Contrat** : embuscades de la Confrérie du Couvercle (−2 CA le premier tour), marché +25 %. 4 embuscades vaincues → Maître Serrure. On peut racheter le contrat (niveau × 350 or).
  - Tuer Vermeille : plus aucun marchand dans l'Abîme et contrat immédiat.
- Garde contre le double clic : 1 seconde après une action (0,45 s en combat ; navigation et filtres libres).

## 2026-12-18 — Illustrations lot 5
- Objets légendaires : image dorée propre à chaque type (it/g_*.jpg).
- Abîme : 8 curios (ab/<id>.jpg) et 4 barrières (ab/b_*.jpg) illustrés.
- Quêtes : 6 scènes (sc/*.jpg, table QSCN) et portraits des personnages (pnj/*.jpg) : le premier personnage nommé dans le texte de l'étape apparaît à droite.
- Grimbald a son portrait (mon/grimbald.jpg) ; Grimbald et Vermeille apparaissent dans leur boutique.

## Brèche du Monde : vie du titan (2026-12-18)
- Le titan se règle sur le niveau du joueur +1 (stats réduites sous le niveau de base du monstre).
- PV = le plus grand de 1,4 × la semaine d'effort du plus fort joueur actif et 60 % de l'effort total des joueurs actifs.
- Les niveaux des joueurs actifs (sauvegarde dans les 7 jours avant lundi, ou depuis) sont figés au premier appel de la semaine : `supabase/breche_du_monde_titan.sql`.
- Dégâts moyens par assaut et par niveau : tableau `WBA`, issu de `simulation/titan30.js`.

## États de combat à choix (2026-12-19)
- **Englouti** (Ver pourpre, Mimique, Maître Serrure) : le héros est avalé jusqu'à 4 tours ; l'acide le ronge à chaque tour, les autres monstres ne peuvent plus l'atteindre. Choix : frapper de l'intérieur (désavantage) ou s'extirper (jet de FOR contre le DD de la créature). Libéré si la créature meurt.
- **Paralysé / Envoûté** : jusqu'à 2 tours ; à chaque tour, jet de CON (paralysie) ou de SAG (chant). Réussite : le héros agit tout de suite. Les ennemis frappent un héros paralysé avec avantage.
- Avantage et désavantage : deux d20, le journal affiche les deux jets.
- Badges avec description sur la carte du héros.

## Illustrations lot 6 (2026-12-19)
- Loup blanc (`mon/loupblanc.jpg`), portraits de Pip et Rikkit (`pnj/`), 4 talismans (`it/talisman_*.jpg`), emblèmes de guilde (`gu/*.png`, remplacent les blasons SVG), Balance, Horloge et Miroir d'Aurvandel (`ab/`), cadavre d'un Éveillé (`cur/cadavre.jpg`).

## Arène des Éveillés (2026-12-19)
- Liste des joueurs actifs depuis 14 jours (`arena_list()`, fiche de combat seulement) ; défi contre leur reflet piloté par l'IA, un par adversaire et par jour.
- Honneur et or comme pour les gladiateurs, pas d'XP. Le défenseur voit les défis reçus (`arena_duels`).
- Script : `supabase/arene.sql`.

## Guildes de joueurs (2026-12-21)
- Fondation à 50 000 or : nom, devise, bonus (+1 CA, +10 % d'or ou +10 % d'XP), emblème composé dans un éditeur (6 écus, 6 partitions, 10 couleurs, 24 symboles, 4 cimiers, 4 supports ; pièces dans `ge/`).
- Points de guilde (Brèche du Monde, quêtes, brèches, gardiens de l'Abîme, arène ; 50 par action, 300 par jour et par membre), objectif choisi par le chef, arbre de talents en 3 branches (Guerre, Fortune, Vie de guilde), coûts 400 / 900 / 1600.
- Les trois factions de l'histoire restent en dessous, inchangées pour l'instant.
- Script : `supabase/guildes.sql`.
