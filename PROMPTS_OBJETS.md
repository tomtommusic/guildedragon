# Prompts Lumo — illustrations d'objets

Style commun à coller au début de **chaque** prompt :

> Square 1:1 inventory icon for a dark fantasy role-playing game, detailed painterly digital art in the style of Diablo IV item art. One single object, centered, seen at a slight three-quarter angle, filling about 80 % of the frame. Plain very dark background (near black, slight warm brown vignette), soft rim light, subtle glow. No text, no frame, no hands, no character, no other objects.

Envoie-moi les images telles quelles : je les recadre en 512×512 et je les branche (fichier `it/<clé>.jpg`).
Tant qu'une image manque, le jeu garde l'icône actuelle.

---

## 1. Les 6 objets uniques (une illustration chacun)

| Clé | Objet | Prompt (après le style commun) |
|---|---|---|
| `u_matriarche0` | Collier d'os de la Matriarche | A crude tribal necklace of small bones and fangs strung on a leather cord, every bone carved with tooth marks, a large kobold skull pendant in the middle, dried blood stains, faint sickly green glow. |
| `u_matriarche1` | Peau de la meute | A ragged hooded cloak stitched together from dozens of small scaly reddish kobold hides, crude leather stitches, a necklace of claws at the collar, smoke drifting from it, faint ember glow at the edges. |
| `u_chevalier0` | Heaume sans visage | A closed great helm of black steel with a perfectly smooth faceless front, no eye slits, no visor, polished like dark glass, thin silver filigree, cold pale mist seeping from the seams. |
| `u_chevalier1` | Miroir sans reflet | A round knight's shield whose face is a polished black mirror that reflects nothing but darkness, ornate silver rim with thorny engravings, a faint pale ghostly shimmer on the surface. |
| `u_echo0` | Écaille d'Aurvandel | A silver ring set with a single large glowing blue dragon scale instead of a gem, the scale softly pulsing like a heartbeat, frosty blue light, tiny runes on the band. |
| `u_echo1` | Mue d'Aurvandel | An elegant chest armor made of shed translucent blue dragon scales, light seems frozen inside it, crystalline sheen, delicate as a feather, pale blue glow. |

---

## 2. Images générales (une par type d'objet)

Elles servent pour tous les objets communs, magiques, rares et épiques du même type.

| Clé | Type | Prompt (après le style commun) |
|---|---|---|
| `w_lame` | Épée | A steel longsword with a simple crossguard and leather-wrapped grip, lying diagonally. |
| `w_dague` | Dague / rapière | A slender curved dagger with an elegant guard, dark steel blade, lying diagonally. |
| `w_baton` | Bâton | A tall wooden mage staff with a carved head holding a small glowing crystal, shown diagonally. |
| `w_arc` | Arc | A recurve wooden bow with leather grip and taut string, shown diagonally, one arrow beside it. |
| `w_masse` | Masse | A flanged iron mace with a leather-wrapped haft, shown diagonally. |
| `w_poings` | Armes de poing | A pair of martial arts hand wraps with small steel knuckle plates, cloth bindings. |
| `a_lourd` | Armure lourde | A plate armor cuirass of steel with riveted pauldrons, front view. |
| `a_leger` | Armure légère | A studded leather jerkin with buckles and straps, front view. |
| `a_robe` | Robe de mage | A mage robe of dark blue cloth with embroidered runes, laid out flat, front view. |
| `a_kimono` | Kimono de moine | A simple martial arts monk gi in earthy colors with a cloth belt, laid out flat. |
| `tete_l` | Casque lourd | A steel knight's helm with a visor, front three-quarter view. |
| `tete` | Coiffe légère | A dark leather hood with a half mask, front three-quarter view. |
| `tete_m` | Coiffe de mage | A thin bronze circlet set with a small gem, resting on dark cloth. |
| `mains` | Gants | A pair of leather and chainmail gauntlets. |
| `pieds` | Bottes | A pair of worn leather travel boots with iron buckles. |
| `cape` | Cape | A folded traveler's cloak of dark wool with a bronze clasp. |
| `amulette` | Amulette | A silver amulet on a chain with an oval gemstone pendant. |
| `anneau` | Anneau | A gold ring with a single small gemstone, close-up. |
| `bouclier` | Bouclier | A round wooden shield with an iron rim and boss, front view. |
| `talisman` | Talisman (main secondaire des lanceurs de sorts) | A small glass orb on a carved wooden stand, softly glowing from within. |

---

## 3. Les 24 nouveaux objets uniques (une illustration chacun)

Très rares, répartis par tranches de niveaux. Les 6 armes uniques (une par famille d'armes) se trouvent à tout niveau.

| Clé | Objet (niveaux) | Prompt (après le style commun) |
|---|---|---|
| `u_braco` | Capuchon du Braconnier (1-5) | A worn green-brown hunter's hood with a short leather half cape, a few feathers and a rabbit-fur trim, smelling of woodsmoke. |
| `u_taupe` | Anneau de la Taupe (1-5) | A crude iron ring caked with dried earth, a small gold nugget set in it, tiny claw scratches on the band, faint warm gold glint. |
| `u_messager` | Bottes du Messager (1-5) | A pair of light leather courier boots with small silver wings stitched on the heels, a rolled sealed letter tucked in one boot, dust trail. |
| `u_pendu` | Cape du Pendu (6-10) | A long grey hooded cloak with a frayed noose rope tied around the collar, tattered hem, pale cold mist around it. |
| `u_loupgris` | Dent du Loup gris (6-10) | A huge grey wolf fang on a braided leather cord, notched with twelve small cuts, a drop of fresh blood on the tip. |
| `u_fossoyeur` | Gants du Fossoyeur (6-10) | A pair of heavy stained leather gravedigger gloves caked with soil, iron rivets on the knuckles, a small rusted shovel charm hanging from the cuff. |
| `u_serments` | Cotte des Sept Serments (11-15) | A chainmail hauberk with a white tabard engraved with seven small sigils in gold, one sigil cracked and darkened. |
| `u_archiviste` | Sceau de l'Archiviste (11-15) | A heavy signet ring with a wax-seal face engraved with an open book and a key, tiny glowing script floating around it. |
| `u_givre` | Couronne de Givre (11-15) | A delicate crown made of icicles and frosted silver, snowflakes drifting around it, pale blue cold glow. |
| `u_cendre` | Pas de Cendre (16-20) | A pair of charred black boots with glowing ember cracks in the leather, smoke rising from the soles. |
| `u_gorgone` | Œil de la Gorgone (16-20) | A bronze amulet holding a single reptilian golden eye with a slit pupil, tiny carved snakes coiling around the frame, the eye looks alive. |
| `u_corbeau` | Manteau du Corbeau (16-20) | A dark cloak made entirely of glossy black raven feathers, the feathers slightly ruffled as if alive, a silver raven skull clasp. |
| `u_ettin` | Poignes de l'Ettin (21-25) | A pair of massive crude giant-sized gauntlets of hammered iron and hide, mismatched, one rusty and one blackened, huge knuckle spikes. |
| `u_geant` | Plastron du Géant de givre (21-25) | A huge breastplate carved from a single slab of blue eternal ice, frost runes inside, cold vapor rolling off it. |
| `u_rakshasa` | Anneau du Rakshasa (21-25) | An ornate golden ring shaped like a tiger head with ruby eyes, the claws of the tiger holding a dark violet gem, subtle demonic purple glow. |
| `u_ysmael` | Couronne d'Ysmaël (26-30) | A dark iron lich crown with jagged spikes, set with a cold green soul gem, wisps of necrotic green smoke, bone ornaments. |
| `u_brasier` | Cœur de Brasier (26-30) | A pendant holding a glowing ember heart encased in black iron filigree, molten orange light pulsing from inside, sparks. |
| `u_abime` | Bottes de l'Abîme (26-30) | A pair of dark armored boots of black metal veined with violet light, abyssal purple mist curling around them, small cracked runes. |
| `u_w_lame` | Brise-Serment (épée) | A dark steel longsword with a broken oath ribbon tied to the crossguard, a crack of red light running along the blade. |
| `u_w_dague` | Dernier Murmure (dague) | A thin black dagger with a curved blade, a silent violet mist trailing from the edge, a single drop of blood at the tip. |
| `u_w_baton` | Bâton des Mille Lunes (bâton) | A tall pale wooden staff topped by a clear crystal sphere holding dozens of tiny glowing moons, silver vines around the shaft. |
| `u_w_arc` | Arc du Chasseur d'Étoiles (arc) | An elegant longbow of dark wood with a glowing string made of starlight, small stars sparkling along the limbs. |
| `u_w_masse` | Marteau de l'Aube (masse) | A heavy warhammer with a golden head shaped like a rising sun, radiant warm dawn light. |
| `u_w_poings` | Poings du Tonnerre (armes de poing) | A pair of silk hand wraps with small steel knuckle plates crackling with blue lightning. |

---

## 4. Légendaires

Ils restent tirés au hasard : ils utilisent l'image générale de leur type, dans un cadre lumineux doré.
