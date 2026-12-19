# Prompts — talismans des lanceurs de sorts (4 images)

Aujourd'hui, tous les talismans partagent la même image : un orbe de verre.
Avec ces 4 images, chaque famille a la sienne :

| Niveaux | Objet | Image |
|---|---|---|
| 1 à 5 | Fétiche | `talisman_fetiche` (nouvelle) |
| 6 à 9 | Grimoire usé | `talisman_grimoire` (nouvelle) |
| 10 à 11 et 18 à 23 | Orbe de verre, Orbe astral | `talisman` (l'orbe actuel, inchangé) |
| 12 à 17 | Focus de cristal | `talisman_cristal` (nouvelle) |
| 24 et plus | Relique ancienne | `talisman_relique` (nouvelle) |

Les talismans légendaires gardent leur image dorée actuelle.

---

## Prompt à coller tel quel (une seule demande, 4 images)

```
Generate 4 separate images, one per item below, in this exact order. Every image uses the same style:
Square 1:1 inventory icon for a dark fantasy role-playing game, detailed painterly digital art in the style of Diablo IV item art. One single object, centered, seen at a slight three-quarter angle, filling about 80 % of the frame. Plain very dark background (near black, slight warm brown vignette), soft rim light, subtle glow. No text, no frame, no hands, no character, no other objects.

1. A crude shamanic fetish: a small figure of twisted wood and bound twigs, wrapped in leather cord, with feathers, beads and a tiny animal skull tied to it, faint green glow in its hollow eyes.
2. A worn spellbook: a thick old leather grimoire with cracked corners, brass clasps and a loose ribbon bookmark, a few loose yellowed pages sticking out, a faint blue glow leaking from between the pages.
3. A crystal spell focus: a long clear quartz crystal point set in a silver claw mount on a short wooden grip, pale violet light pulsing inside the crystal.
4. An ancient relic: a small reliquary of tarnished gold and dark stone shaped like a lantern, with a glass window showing a glowing fragment of bone inside, worn engravings of forgotten runes.
```

Fichiers à me renvoyer, dans cet ordre : `talisman_fetiche`, `talisman_grimoire`, `talisman_cristal`, `talisman_relique`.
Je les recadre en 512 × 512 et je les branche. Tant qu'une image manque, le jeu garde l'orbe.
