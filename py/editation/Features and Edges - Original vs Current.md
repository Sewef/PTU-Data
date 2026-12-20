# Features and Edges — Original vs Current

**Old:** [original Editation document](PTU%201.05%20Editation.md); [feature and edge extract](PTU%201.05%20Editation%20-%20Features%20and%20Edges.md).

**Current:** [features_homebrew.json](../../ptu/data/features/features_homebrew.json) and [edges_homebrew.json](../../ptu/data/edges/edges_homebrew.json). The JSON is authoritative for this comparison; neither dataset was modified.

This is a wording/field comparison, not a balance assessment. Reference tokens are compared by displayed label. Markdown escapes, bold, Unicode composition, case, whitespace, bullet markers, Pokémon/Pokemon and Poké Ball/Poke Ball spelling, punctuation spacing, terminal full stops, and typographic quote/dash differences are ignored. Effect and Description are treated as the same field for edges. Tags, costs, prerequisites, frequency, triggers, targets, and rule text are compared. JSON source and category metadata are excluded because the old text does not supply them.

The old [Hobbyist] tag is redundant for entries explicitly included in Dilettante's current Homebrew lists. Its absence is treated as an intentional representation change for those entries; other tag differences remain visible.

Class wrappers are excluded; named recipes, move templates, terrain talents, and Power Manipulations are included. Terrain table rows are matched to their current named talents; the table's Static frequency is applied to all its rows, including the two without a printed frequency. Shared Style Expert definitions are compared separately against each current branch. Branch expansion and wording changes can therefore appear even when their meaning is equivalent. A missing name is a review item, not proof that a rule was removed.

## Coverage

| Kind | Original named blocks | Changed current matches | Same after normalization | Unmatched old blocks |
| --- | ---: | ---: | ---: | ---: |
| Feature | 236 | 95 | 152 | 1 |
| Edge | 14 | 2 | 12 | 0 |

## Review highlights

These are differences to review, not instructions to restore the old wording.

- **Field placement:** Vim and Vigor's original Target appears as Trigger in the JSON; Sage's Benediction's original Trigger appears as Target. Check these as possible field-mapping errors.
- **Hobbyist — intentional:** eligibility for the formerly tagged edges and features is now listed in Dilettante's Homebrew field. Missing redundant [Hobbyist] tags are excluded from the differences for those listed entries.
- **Arcane weapon tiers:** the original's separate Arcane Weapon Moves section explicitly uses Adept/Master and explains that it aligns arcane and ordinary weapons. Soul Investment uses Adept/Master in both the original and current data. Expanded Repertoire's current text specifies Novice Arcane, whereas the original says ‘Adept Weapon or Arcane Weapon Move’. The original tier change was intentional; deciding which system the current rules should use requires checking the current weapon-move rules.
- **Rainbow Gem:** the original includes an item block among Artificer features. It has no named counterpart in the two requested JSON files. This comparison does not search the item dataset.

## Previously reported clauses

- **Corrupt Blood:** the previously reported clause is present in the current JSON.
- **Surefooted – Mountain Terrain:** the previously reported clause is present in the current JSON.

## Changed-entry index

| Kind | Current entry | Different fields | Old block line |
| --- | --- | --- | ---: |
| Feature | [Enduring Soul / Default / Vim and Vigor](#feature-enduring-soul--default--vim-and-vigor) | Target, Tags, Trigger | 198 |
| Feature | [Type Ace / Dragon / Tyrant's Roar](#feature-type-ace--dragon--tyrants-roar) | Prerequisites | 206 |
| Feature | [Type Ace / Dragon / Highlander](#feature-type-ace--dragon--highlander) | Prerequisites, Target | 212 |
| Feature | [Type Ace / Dragon / Unconquerable](#feature-type-ace--dragon--unconquerable) | Prerequisites | 219 |
| Feature | [Type Ace / Dragon / This Will Not Stand](#feature-type-ace--dragon--this-will-not-stand) | Prerequisites | 225 |
| Feature | [Researcher / Occultism / Witch Hunter](#feature-researcher--occultism--witch-hunter) | Prerequisites | 235 |
| Feature | [Researcher / Occultism / Immutable Mind](#feature-researcher--occultism--immutable-mind) | Trigger | 259 |
| Feature | [Researcher / Artificer / Crystal Artificer](#feature-researcher--artificer--crystal-artificer) | Prerequisites, Effects, Effect | 270 |
| Feature | [Researcher / Artificer / Crystal Resonance](#feature-researcher--artificer--crystal-resonance) | Effect | 275 |
| Feature | [Researcher / Paleontology / Fossil Restoration](#feature-researcher--paleontology--fossil-restoration) | Prerequisites | 306 |
| Feature | [Researcher / Paleontology / Ancient Heritage](#feature-researcher--paleontology--ancient-heritage) | Target | 312 |
| Feature | [Researcher / Pokémon Caretaking / Pusher](#feature-researcher--pokémon-caretaking--pusher) | Prerequisites, Effect | 340 |
| Feature | [Researcher / Pokémon Caretaking / This One's Special, I Know It](#feature-researcher--pokémon-caretaking--this-ones-special-i-know-it) | Prerequisites, Traits, Frequency, Note | 346 |
| Feature | [Researcher / Pokémon Caretaking / Skill Trainer](#feature-researcher--pokémon-caretaking--skill-trainer) | Effect | 360 |
| Feature | [Chronicler / Default / Archival Training](#feature-chronicler--default--archival-training) | All Rank Prerequisites, Rank 1 Prerequisites, Rank 2 Prerequisites | 386 |
| Feature | [Fashionista / Default / Dashing Makeover](#feature-fashionista--default--dashing-makeover) | Effect | 430 |
| Feature | [Fashionista / Default / Style is Eternal](#feature-fashionista--default--style-is-eternal) | Trigger | 437 |
| Feature | [Fashionista / Default / Dress to Impress](#feature-fashionista--default--dress-to-impress) | Frequency | 464 |
| Feature | [Fashionista / Default / Design Time](#feature-fashionista--default--design-time) | Effect | 471 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Contest Trends](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--contest-trends) | Effect | 477 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--basic-fashion) | Cost | 482 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Slick Fashion](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--basic-fashion--slick-fashion) | Effect | 503 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Practical Fashion](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--practical-fashion) | Effect | 507 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Focused Fashion](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--focused-fashion) | Effect | 511 |
| Feature | [Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Incense Maker](#feature-fashionista--default--fashionista-recipes--fashionista-recipes--incense-maker) | Effect | 515 |
| Feature | [Coordinator / Default / Reliable Performance](#feature-coordinator--default--reliable-performance) | Frequency | 564 |
| Feature | [Coordinator / Default / Innovation Moves / Template #3](#feature-coordinator--default--innovation-moves--template-3) | Class | 594 |
| Feature | [Juggler / Default / You Deserve A Rest](#feature-juggler--default--you-deserve-a-rest) | Choose One Effect, Effect | 676 |
| Feature | [Type Ace / Fairy / Fairy Lights](#feature-type-ace--fairy--fairy-lights) | Prerequisites | 713 |
| Feature | [Type Ace / Fairy / Arcane Favor](#feature-type-ace--fairy--arcane-favor) | Prerequisites | 719 |
| Feature | [Type Ace / Fairy / Fey Trance](#feature-type-ace--fairy--fey-trance) | Prerequisites | 725 |
| Feature | [Type Ace / Fairy / Fairy Rite](#feature-type-ace--fairy--fairy-rite) | Prerequisites | 732 |
| Feature | [Type Ace / Fighting / Close Quarters Mastery](#feature-type-ace--fighting--close-quarters-mastery) | Prerequisites, Frequency, Effect, Target | 740 |
| Feature | [Type Ace / Fighting / Brawler](#feature-type-ace--fighting--brawler) | Prerequisites | 748 |
| Feature | [Type Ace / Fighting / Face Me, Whelp](#feature-type-ace--fighting--face-me-whelp) | Prerequisites | 755 |
| Feature | [Type Ace / Fighting / Smashing Punishment](#feature-type-ace--fighting--smashing-punishment) | Prerequisites | 760 |
| Feature | [Type Ace / Psychic / Psionic Sponge](#feature-type-ace--psychic--psionic-sponge) | Prerequisites | 769 |
| Feature | [Type Ace / Psychic / Mindbreak](#feature-type-ace--psychic--mindbreak) | Prerequisites, Frequency, Trigger, Effect, Tags, Target | 774 |
| Feature | [Type Ace / Psychic / Psychic Resonance](#feature-type-ace--psychic--psychic-resonance) | Prerequisites | 780 |
| Feature | [Type Ace / Psychic / Force of Will](#feature-type-ace--psychic--force-of-will) | Prerequisites | 787 |
| Feature | [Athlete / Default / Athlete](#feature-athlete--default--athlete) | Prerequisites (alternative) | 796 |
| Feature | [Athlete / Default / Athletic Moves](#feature-athlete--default--athletic-moves) | Athlete Moves | 834 |
| Feature | [Survivalist / Default / Natural Fighter](#feature-survivalist--default--natural-fighter) | Effect | 911 |
| Feature | [Survivalist / Default / Terrain Talent](#feature-survivalist--default--terrain-talent) | Tags, Note | 950 |
| Feature | [Survivalist / Default / Adaptive Geography](#feature-survivalist--default--adaptive-geography) | Effect | 957 |
| Feature | [Survivalist / Default / Terrain Talents / Arctic Pilgrim – Tundra Terrain](#feature-survivalist--default--terrain-talents--arctic-pilgrim--tundra-terrain) | Effect | 973 |
| Feature | [Survivalist / Default / Terrain Talents / Dune Walker – Desert Terrain](#feature-survivalist--default--terrain-talents--dune-walker--desert-terrain) | Effect | 977 |
| Feature | [Commander / Default / Battle Conductor](#feature-commander--default--battle-conductor) | Prerequisites, Frequency | 1011 |
| Feature | [Commander / Default / Tip the Scales](#feature-commander--default--tip-the-scales) | Frequency | 1018 |
| Feature | [Style Expert / Beauty / Style Expert](#feature-style-expert--beauty--style-expert) | Prerequisites, Prerequisites (alternative), Effect, Note | 1026 |
| Feature | [Style Expert / Cool / Style Expert](#feature-style-expert--cool--style-expert) | Prerequisites, Prerequisites (alternative), Effect, Note | 1026 |
| Feature | [Style Expert / Cute / Style Expert](#feature-style-expert--cute--style-expert) | Prerequisites, Prerequisites (alternative), Effect, Note | 1026 |
| Feature | [Style Expert / Smart / Style Expert](#feature-style-expert--smart--style-expert) | Prerequisites, Prerequisites (alternative), Effect, Note | 1026 |
| Feature | [Style Expert / Tough / Style Expert](#feature-style-expert--tough--style-expert) | Prerequisites, Prerequisites (alternative), Effect, Note | 1026 |
| Feature | [Style Expert / Beauty / Style Flourish](#feature-style-expert--beauty--style-flourish) | Prerequisites, Trigger, Battle Effect | 1035 |
| Feature | [Style Expert / Cool / Style Flourish](#feature-style-expert--cool--style-flourish) | Prerequisites, Trigger, Battle Effect | 1035 |
| Feature | [Style Expert / Cute / Style Flourish](#feature-style-expert--cute--style-flourish) | Prerequisites, Trigger, Battle Effect | 1035 |
| Feature | [Style Expert / Smart / Style Flourish](#feature-style-expert--smart--style-flourish) | Prerequisites, Trigger, Battle Effect | 1035 |
| Feature | [Style Expert / Tough / Style Flourish](#feature-style-expert--tough--style-flourish) | Prerequisites, Trigger, Battle Effect | 1035 |
| Feature | [Style Expert / Beauty / Style Entrainment](#feature-style-expert--beauty--style-entrainment) | Prerequisites, Effect | 1043 |
| Feature | [Style Expert / Cool / Style Entrainment](#feature-style-expert--cool--style-entrainment) | Prerequisites, Effect | 1043 |
| Feature | [Style Expert / Cute / Style Entrainment](#feature-style-expert--cute--style-entrainment) | Prerequisites, Effect | 1043 |
| Feature | [Style Expert / Smart / Style Entrainment](#feature-style-expert--smart--style-entrainment) | Prerequisites, Effect | 1043 |
| Feature | [Style Expert / Tough / Style Entrainment](#feature-style-expert--tough--style-entrainment) | Prerequisites, Effect | 1043 |
| Feature | [Style Expert / Beauty / Beautiful Ballet](#feature-style-expert--beauty--beautiful-ballet) | Rank 1 Prerequisites | 1056 |
| Feature | [Style Expert / Beauty / Fabulous Max](#feature-style-expert--beauty--fabulous-max) | Contest Effect, Battle Effect | 1066 |
| Feature | [Style Expert / Cool / Cool Conduct](#feature-style-expert--cool--cool-conduct) | Rank 1 Prerequisites | 1079 |
| Feature | [Style Expert / Cool / Action Hero Stunt](#feature-style-expert--cool--action-hero-stunt) | Frequency | 1096 |
| Feature | [Style Expert / Cute / Cute Cuddle](#feature-style-expert--cute--cute-cuddle) | Rank 1 Prerequisites | 1103 |
| Feature | [Style Expert / Smart / Smart Scheme](#feature-style-expert--smart--smart-scheme) | Rank 1 Prerequisites | 1126 |
| Feature | [Style Expert / Smart / Calculated Assault](#feature-style-expert--smart--calculated-assault) | Trigger | 1136 |
| Feature | [Style Expert / Smart / Learn From Your Mistakes](#feature-style-expert--smart--learn-from-your-mistakes) | Trigger, Effect | 1143 |
| Feature | [Style Expert / Tough / Tough Tumble](#feature-style-expert--tough--tough-tumble) | Rank 1 Prerequisites | 1149 |
| Feature | [Sage / Default / Sage's Benediction](#feature-sage--default--sages-benediction) | Trigger, Target | 1194 |
| Feature | [Ninja / Default / Ninja's Arsenal](#feature-ninja--default--ninjas-arsenal) | Effect | 1235 |
| Feature | [Ninja / Default / Weightless Step](#feature-ninja--default--weightless-step) | Prerequisites | 1260 |
| Feature | [Oracle / Default / Divination / Augury](#feature-oracle--default--divination--augury) | Effect | 1286 |
| Feature | [Oracle / Default / Divination / Scrying](#feature-oracle--default--divination--scrying) | Effect | 1288 |
| Feature | [Oracle / Default / Two-Second Preview](#feature-oracle--default--two-second-preview) | Tags | 1309 |
| Feature | [Earth Shaker / Default / Earth Shaker](#feature-earth-shaker--default--earth-shaker) | Effect | 1327 |
| Feature | [Earth Shaker / Default / Earth Mother's Blessing](#feature-earth-shaker--default--earth-mothers-blessing) | Rank 1 Prerequisites | 1339 |
| Feature | [Earth Shaker / Default / Tectonic Shift](#feature-earth-shaker--default--tectonic-shift) | Prerequisites | 1365 |
| Feature | [Marksman / Default / Aiming Down The Sights](#feature-marksman--default--aiming-down-the-sights) | Effect | 1426 |
| Feature | [Marksman / Default / Dead-Eye Shot](#feature-marksman--default--dead-eye-shot) | Frequency | 1457 |
| Feature | [Rune Master / Default / Rewrite](#feature-rune-master--default--rewrite) | Target | 1471 |
| Feature | [Rune Master / Default / Ley Lines](#feature-rune-master--default--ley-lines) | Target, Trigger | 1514 |
| Feature | [Arcanist / Default / Signature Manipulations](#feature-arcanist--default--signature-manipulations) | Rank 2 Prerequisites | 1546 |
| Feature | [Arcanist / Default / Soul Investment](#feature-arcanist--default--soul-investment) | Tags | 1562 |
| Feature | [Shade Caller / Default / Shade Caller](#feature-shade-caller--default--shade-caller) | Effect | 1600 |
| Feature | [Shade Caller / Default / Sharpen Shadows](#feature-shade-caller--default--sharpen-shadows) | Effect | 1624 |
| Feature | [Shade Caller / Default / Heart of Darkness](#feature-shade-caller--default--heart-of-darkness) | Effect | 1630 |
| Feature | [Apparition / Default / Shadow Arms](#feature-apparition--default--shadow-arms) | Effect | 1650 |
| Feature | [Apparition / Default / Haunted Wounds](#feature-apparition--default--haunted-wounds) | Trigger | 1681 |
| Edge | [Expanded Repertoire](#edge-expanded-repertoire) | Effect | 1839 |
| Edge | [Bare Necessities](#edge-bare-necessities) | Prerequisites | 1843 |
| Feature | [General / Default / Ravager Orders / Strike There!](#feature-general--default--ravager-orders--strike-there) | Effect | 1892 |
| Feature | [General / Default / Walk It Off](#feature-general--default--walk-it-off) | Frequency, Effect | 1921 |

## Changed entries

Only differing fields are shown. Old/current wording is reproduced below each field.

### Feature: Enduring Soul / Default / Vim and Vigor

Old document: line 198 (Enduring Soul).

**Target**

Old:

> Your Pokémon with at least 2 Tutor Points remaining

Current:

> (absent)

**Tags**

Old:

> (absent)

Current:

> [+HP]

**Trigger**

Old:

> (absent)

Current:

> Your Pokémon with at least 2 Tutor Points

### Feature: Type Ace / Dragon / Tyrant's Roar

Old document: line 206 (Dragon Ace).

**Prerequisites**

Old:

> Type Ace, Dragon as Chosen Type

Current:

> Type Ace (Dragon)

### Feature: Type Ace / Dragon / Highlander

Old document: line 212 (Dragon Ace).

**Prerequisites**

Old:

> Tyrant's Roar, Type-Linked Skill at Adept

Current:

> Tyrant's Roar, Adept Command or Intimidate

**Target**

Old:

> Your Pokémon

Current:

> Your Dragon-Type Pokémon

### Feature: Type Ace / Dragon / Unconquerable

Old document: line 219 (Dragon Ace).

**Prerequisites**

Old:

> Tyrant's Roar, Type-Linked Skill at Expert

Current:

> Tyrant's Roar, Expert Command or Intimidate

### Feature: Type Ace / Dragon / This Will Not Stand

Old document: line 225 (Dragon Ace).

**Prerequisites**

Old:

> Tyrant's Roar, Type-Linked Skill at Master

Current:

> Tyrant's Roar, Master Command or Intimidate

### Feature: Researcher / Occultism / Witch Hunter

Old document: line 235 (Occultism).

**Prerequisites**

Old:

> Novice Occult Education

Current:

> Occultism Research Field, Novice Occult Education

### Feature: Researcher / Occultism / Immutable Mind

Old document: line 259 (Occultism).

**Trigger**

Old:

> You are hit by a Psychic, Ghost, or Dark-Type Move

Current:

> You're hit by a Psychic, Ghost, or Dark-Type Move

### Feature: Researcher / Artificer / Crystal Artificer

Old document: line 270 (Artificer).

**Prerequisites**

Old:

> Gem Lore

Current:

> Artificer Research Field, Gem Lore

**Effects**

Old:

> You may use any Crystal Artificer Recipe for which you qualify.

Current:

> (absent)

**Effect**

Old:

> (absent)

Current:

> You may use any Crystal Artificer Recipe for which you qualify.

### Feature: Researcher / Artificer / Crystal Resonance

Old document: line 275 (Artificer).

**Effect**

Old:

> You roll an additional 3d6 when determining how many Shards you find when Dowsing. Additionally, while you have a Shard in your Main Hand and/or Off-Hand, you gain one of the following benefits, depending on the color of the Shard(s):
> * Red: 	You gain a +5 damage bonus with Special Attacks.
> * Orange: You gain a +5 damage bonus with Physical Attacks.
> * Yellow: You gain 5 DR against Physical Attacks.
> * Green: Your Initiative is increased by +5.
> * Blue: 	You gain 5 DR against Special Attacks.
> * Violet: 	You gain +2 Evasion against Status-Class Attacks.

Current:

> You roll an additional 3d6 when determining how many Shards you find when Dowsing. Additionally, while you have a Shard in your Main Hand and/or Off-Hand, you gain one of the following benefits, depending on the color of the Shard(s):
> » Red: You gain a +5 damage bonus with Special Attacks
> » Orange: You gain a +5 damage bonus with Physical Attacks.
> » Yellow: You gain 5 DR against Physical Attacks.
> » Green: Your Initiative is increased by +5.
> » Blue: You gain 5 DR against Special Attacks.
> » Violet: You gain +2 Evasion against Status-Class Attacks.

### Feature: Researcher / Paleontology / Fossil Restoration

Old document: line 306 (Paleontology).

**Prerequisites**

Old:

> Paleontologist, Novice Pokémon Education

Current:

> Paleontology Research Field, Paleontologist, Novice Pokémon Education

### Feature: Researcher / Paleontology / Ancient Heritage

Old document: line 312 (Paleontology).

**Target**

Old:

> Your Pokémon with at least 2 Tutor Points remaining

Current:

> Your Fossil Pokémon with at least 2 Tutor Points remaining

### Feature: Researcher / Pokémon Caretaking / Pusher

Old document: line 340 (Pokémon Caretaking).

**Prerequisites**

Old:

> Novice Pokémon Education

Current:

> Pokémon Caretaking Research Field, Novice Pokémon Education

**Effect**

Old:

> Your Pokémon gain the Basic Ranged Attacks, Aura Pulse, Enticing Bait, Extended Invisibility, Far Reading, Precise Treadings, Seismometer, TK Mastery, and Trail Sniffer Poke Edges automatically if they qualify for them, without having to invest any Tutor Points.

Current:

> Your Pokémon gain the Basic Ranged Attacks, Aura Pulse, Enticing Bait, Extended Invisibility, Far Reading, Precise Threadings, Seismometer, TK Mastery, and Trail Sniffer Poke Edges automatically if they qualify for them, without having to invest any Tutor Points.

### Feature: Researcher / Pokémon Caretaking / This One's Special, I Know It

Old document: line 346 (Pokémon Caretaking).

**Prerequisites**

Old:

> Pusher
> Special – Free Action

Current:

> Pusher

**Traits**

Old:

> * Altered Type: Replace one of the Pokémon's Types with a Type of your choice that one of its parents possesses. Ask the GM to help you adjust the Pokemon's Move List and Abilities to properly fit the new Type.
> * Altered Ability: The Pokémon's starting Ability is one not normally native to its Species; ask the GM to help you with this.
> * Unique Move: The Pokémon knows a Move that matches one of its Types, but that is not normally available to its Species; ask the GM for help determining this Move.
> * Exceptionally Powerful: Increase two of the Pokémon's Base Stats by +2 each, and 	the Pokemon hatches at a Level equal to 5 + your Pokemon Education Rank doubled.
> * Savant: The Pokemon gains a Skill Template. You are not limited to the examples in the book, but must follow the same rules as them. Ask your GM for help assigning the Skills. Additionally, the Pokemon may use any Manipulate Maneuver for which it has Ranks in the necessary Skill, and may attempt to improve a wild Pokemon's Disposition if it possesses Ranks in Charm.
> * Note: If the Skill Templates optional rule is already in effect, Savant's effect is as follows: The Pokemon is born with +1d6 in two Skills it has access to, or with Novice Ranks and a +2 bonus in two Skills it would not normally have access to. When the Pokemon reaches Levels 25 and 40, it may increase one of these Skills by 1d6 or by +2, and the other Skill by the other value. Additionally, the Pokemon may use any Manipulate Maneuver for which it has Ranks in the necessary Skill, and may attempt to improve a wild Pokemon's Disposition if it possesses Ranks in Charm.

Current:

> » Altered Type: Replace one of the Pokémon's Types with a Type of your choice that one of its parents possesses. Ask the GM to help you adjust the Pokémon's Move List and Abilities to properly fit the new Type.
> » Altered Ability: The Pokémon's starting Ability is one not normally native to its Species; ask the GM to help you with this.
> » Unique Move: The Pokémon knows a Move that matches one of its Types, but that is not normally available to its Species; ask the GM for help determining this Move.
> » Exceptionally Powerful: Increase two of the Pokémon's Base Stats by +2 each, and the Pokémon hatches at a Level equal to 5 + your Pokémon Education Rank doubled.
> » Savant: The Pokémon gains a Skill Template. You are not limited to the examples in the book, but must follow the same rules as them. Ask your GM for help assigning the Skills. Additionally, the Pokémon may use any Manipulate Maneuver for which it has Ranks in the necessary Skill, and may attempt to improve a wild Pokémon's Disposition if it possesses Ranks in Charm.

**Frequency**

Old:

> (absent)

Current:

> Special — Free Action

**Note**

Old:

> (absent)

Current:

> If the Skill Templates optional rule is already in effect, Savant's effect is as follows: The Pokémon is born with +1d6 in two Skills it has access to, or with Novice Ranks and a +2 bonus in two Skills it would not normally have access to. When the Pokémon reaches Levels 25 and 40, it may increase one of these Skills by 1d6 or by +2, and the other Skill by the other value. Additionally, the Pokémon may use any Manipulate Maneuver for which it has Ranks in the necessary Skill, and may attempt to improve a wild Pokémon's Disposition if it possesses Ranks in Charm.

### Feature: Researcher / Pokémon Caretaking / Skill Trainer

Old document: line 360 (Pokémon Caretaking).

**Effect**

Old:

> For each of your Pokémon that has been Trained during this time, choose a Skill; that Skill becomes Pushed until an Extended Rest is taken. Pokémon roll +1d6 with Pushed Skills, unless that would cause the Pokémon to roll more than 6d6; if so, that Pokémon rolls with a +3 Bonus instead. A Pokémon may have only one Pushed Skill at a time.

Current:

> For each of your Pokémon that has been Trained during this time, choose a Skill; that Skill becomes Pushed until an Extended Rest is taken. Pokémon rolls +1d6 with Pushed Skills, unless that would cause you to roll more than 6d6; if so, that Pokémon rolls with a +3 Bonus instead. A Pokémon may have only one Pushed Skill at a time.

### Feature: Chronicler / Default / Archival Training

Old document: line 386 (Chronicler).

**All Rank Prerequisites**

Old:

> Chronicler

Current:

> (absent)

**Rank 1 Prerequisites**

Old:

> (absent)

Current:

> Chronicler

**Rank 2 Prerequisites**

Old:

> (absent)

Current:

> Chronicler

### Feature: Fashionista / Default / Dashing Makeover

Old document: line 430 (Fashionista).

**Effect**

Old:

> When you activate Dashing Makeover, choose one Equipment or Held Item you can create. While this Feature is Bound, the target gains the effects of the chosen item. They do not need to take up an Equipment or Held Item slot to gain this benefit. A target may only be affected by one instance of Dashing Makeover at a time.

Current:

> When you activate Dashing Makeover, choose one Equipment or Held Item you can create. While this Feature is Bound, the target gains the effects of the chosen item, as long as they would normally be able to equip it (ex: Trainers cannot equip Incense Items).They do not need to take up an Equipment or Held Item slot to gain this benefit. A target may only be affected by one instance of Dashing Makeover at a time.

### Feature: Fashionista / Default / Style is Eternal

Old document: line 437 (Fashionista).

**Trigger**

Old:

> You or your Pokémon are Disarmed or would have their Held Item removed by another effect such as Thief or Covet

Current:

> Your Pokémon is Disarmed or would have their Held Item removed by another effect such as Thief or Covet

### Feature: Fashionista / Default / Dress to Impress

Old document: line 464 (Fashionista).

**Frequency**

Old:

> Scene x2 – Swift Action

Current:

> Scene x2 — Standard Action

### Feature: Fashionista / Default / Design Time

Old document: line 471 (Fashionista).

**Effect**

Old:

> You gain the Designer Ability. You may create the clothes out of whatever suitable material you like, and you may design the outfit for any Trainer or Pokémon instead of yourself. Using the Designer Ability costs 2000 each time, and you may only have one outfit active at a time; if another is created, any previous outfit loses its potency.

Current:

> You gain the Designer Ability. You may create the clothes out of suitable material you like, and you may design the outfit for any Trainer or Pokémon instead of yourself. Using the Designer Ability costs ₽2000 each time, and you may only have one outfit active at a time; if another is created, any previous outfit loses its potency.

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Contest Trends

Old document: line 477 (Fashionista).

**Effect**

Old:

> You can create Contest Accessories for $750, Contest Fashion Items for $500, and Fancy Clothes for $2500.

Current:

> You can create Contest Accessories for ₽750, Contest Fashion Items for ₽500, and Fancy Clothes for ₽2500.

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion

Old document: line 482 (Fashionista).

**Cost**

Old:

> $500

Current:

> ₽500

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Slick Fashion

Old document: line 503 (Fashionista).

**Effect**

Old:

> The holder gains +1 Evasion against Attacks of Opportunity. The holder may activate this item once a Scene as a Free Action to not provoke Attacks of Opportunities for one full round.

Current:

> The holder gains +1 Evasion against Attacks of Opportunity. The holder may activate this item once a Scene as a Free Action to not provoke Attacks of Opportunity for one full round.

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Practical Fashion

Old document: line 507 (Fashionista).

**Effect**

Old:

> You can create Go-Goggles, Safety Goggles, or Winter Cloaks for $750.

Current:

> You can create Go-Goggles, Safety Goggles, or Winter Cloaks for ₽750.

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Focused Fashion

Old document: line 511 (Fashionista).

**Effect**

Old:

> You can create Focus Bands and Focus Sashes for $2000.

Current:

> You can create Focus Bands and Focus Sashes for ₽2000.

### Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Incense Maker

Old document: line 515 (Fashionista).

**Effect**

Old:

> You can create Lax Incense for $1000, Luck Incense for $900, and Full Incense for $450.

Current:

> You can create Lax Incense for ₽1000, Luck Incense for ₽900, and Full Incense for ₽450.

### Feature: Coordinator / Default / Reliable Performance

Old document: line 564 (Coordinator).

**Frequency**

Old:

> Scene x2 – Swift Action Interrupt

Current:

> Scene x2 — Swift Action, Interrupt

### Feature: Coordinator / Default / Innovation Moves / Template #3

Old document: line 594 (Coordinator).

**Class**

Old:

> Versatile

Current:

> Varies

### Feature: Juggler / Default / You Deserve A Rest

Old document: line 676 (Juggler).

**Choose One Effect**

Old:

> The recalled Pokémon is cured of one Persistent Status Affliction; or the recalled Pokémon gains Hit Points equal to 1/3rd its Maximum Hit Points. You Deserve A Rest may only be used once per Pokémon per Scene.

Current:

> (absent)

**Effect**

Old:

> (absent)

Current:

> Choose one: The recalled Pokémon is cured of one Persistent Status Affliction; or the recalled Pokémon gains Hit Points equal to 1/3rd its Maximum Hit Points. You Deserve A Rest may only be used once per Pokémon per Scene.

### Feature: Type Ace / Fairy / Fairy Lights

Old document: line 713 (Fairy Ace).

**Prerequisites**

Old:

> Type Ace, Fairy as Chosen Type

Current:

> Type Ace (Fairy)

### Feature: Type Ace / Fairy / Arcane Favor

Old document: line 719 (Fairy Ace).

**Prerequisites**

Old:

> Fairy Lights, Type-Linked Skill at Adept

Current:

> Fairy Lights, Adept Charm or Guile

### Feature: Type Ace / Fairy / Fey Trance

Old document: line 725 (Fairy Ace).

**Prerequisites**

Old:

> Fairy Lights, Type-Linked Skill at Expert

Current:

> Fairy Lights, Expert Charm or Guile

### Feature: Type Ace / Fairy / Fairy Rite

Old document: line 732 (Fairy Ace).

**Prerequisites**

Old:

> Fairy Lights, Type-Linked Skill at Master

Current:

> Fairy Lights, Master Charm or Guile

### Feature: Type Ace / Fighting / Close Quarters Mastery

Old document: line 740 (Fighting Ace).

**Prerequisites**

Old:

> Type Ace, Fighting as Chosen Type

Current:

> Type Ace (Fighting)

**Frequency**

Old:

> Static

Current:

> Bind 2 AP — Standard Action

**Effect**

Old:

> Your Pokémon's Fighting-Type Moves cause foes to become Marked for 1 full round. Your Fighting-Type Pokémon may also Mark Foes for one full round when hitting with a Grapple, Trip, or Push Maneuver.
> Marked foes take a -X penalty to Accuracy Rolls and a -10 penalty to Damage Rolls on attacks that do not target the Pokemon that Marked them. X is equal to half your Type-Linked Skill Rank. Additionally, Marked Foes provoke an Attack of Opportunity from the Pokémon that Marked them if they Shift out of an adjacent square into a square that is not adjacent, even if they use a Disengage Maneuver. Targets cannot be Marked by more than one Pokémon at a time.

Current:

> While this Feature is Bound, your Pokémon's Fighting-Type Moves cause foes to become Marked for 1 full round. Your Fighting-Type Pokémon may also Mark Foes for one full round when hitting with a Grapple, Trip, or Push Maneuver.
> Marked foes take a -X penalty to Accuracy Rolls and a -10 penalty to Damage Rolls on attacks that do not target the Pokémon that Marked them. X is equal to half your Type-Linked Skill Rank. Additionally, Marked Foes provoke an Attack of Opportunity from the Pokémon that Marked them if they Shift out of an adjacent square into a square that is not adjacent, even if they use a Disengage Maneuver. Targets cannot be Marked by more than one Pokémon at a time.

**Target**

Old:

> (absent)

Current:

> Your Pokémon

### Feature: Type Ace / Fighting / Brawler

Old document: line 748 (Fighting Ace).

**Prerequisites**

Old:

> Close Quarters Mastery, Type-Linked Skill at Adept

Current:

> Close Quarters Mastery, Adept Combat or Intuition

### Feature: Type Ace / Fighting / Face Me, Whelp

Old document: line 755 (Fighting Ace).

**Prerequisites**

Old:

> Close Quarters Mastery, Type-Linked Skill at Expert

Current:

> Close Quarters Mastery, Expert Combat or Intuition

### Feature: Type Ace / Fighting / Smashing Punishment

Old document: line 760 (Fighting Ace).

**Prerequisites**

Old:

> Close Quarters Mastery, Type-Linked Skill at Master

Current:

> Close Quarters Mastery, Master Combat or Intuition

### Feature: Type Ace / Psychic / Psionic Sponge

Old document: line 769 (Psychic Ace).

**Prerequisites**

Old:

> Type Ace, Psychic as Chosen Type

Current:

> Type Ace (Psychic)

### Feature: Type Ace / Psychic / Mindbreak

Old document: line 774 (Psychic Ace).

**Prerequisites**

Old:

> Psionic Sponge, Type-Linked Skill at Adept

Current:

> Psionic Sponge, Adept Focus or Occult Education

**Frequency**

Old:

> 2 AP - Swift Action

Current:

> Bind 2 AP — Standard Action

**Trigger**

Old:

> Your Pokémon uses a damaging Psychic-Type Move

Current:

> (absent)

**Effect**

Old:

> The triggering Move gains a bonus to Accuracy and Effect Range equal to the number of Status Moves known by the triggering Pokémon. If the triggering Pokémon is Psychic-Type, the attack also gains a +3 bonus to damage for each Status Affliction, Other Affliction, and Negative Combat Stage the target has, to a maximum of 3 times your Type-Linked Skill Rank.

Current:

> While this Feature is Bound, the target's damaging Psychic-Type Moves gain a bonus to Accuracy and Effect Range equal to the number of Status Moves known by the triggering Pokémon. If the triggering Pokémon is Psychic-Type, the attack also gains a +3 bonus to damage for each Status Affliction, Other Affliction, and Negative Combat Stage the target has, to a maximum of 3 times your Type-Linked Skill Rank.

**Tags**

Old:

> (absent)

Current:

> [Orders][Stratagem]

**Target**

Old:

> (absent)

Current:

> Your Pokémon

### Feature: Type Ace / Psychic / Psychic Resonance

Old document: line 780 (Psychic Ace).

**Prerequisites**

Old:

> Psionic Sponge, Type-Linked Skill at
> Expert

Current:

> Psionic Sponge, Expert Focus or Occult Education

### Feature: Type Ace / Psychic / Force of Will

Old document: line 787 (Psychic Ace).

**Prerequisites**

Old:

> Psionic Sponge, Type-Linked Skill at
> Master

Current:

> Psionic Sponge, Master Focus or Occult Education

### Feature: Athlete / Default / Athlete

Old document: line 796 (Athlete).

**Prerequisites (alternative)**

Old:

> Novice Athletics, One of Athletic Initiative, Mounted Prowess, Stamina, or Swimmer

Current:

> Novice Athletics, One of Athletic Initiative, Mounted Prowess, Power Boost, Stamina, or Swimmer

### Feature: Athlete / Default / Athletic Moves

Old document: line 834 (Athlete).

**Athlete Moves**

Old:

> * Rank 1: Bind, Block, Slam, Strength
> * Rank 2: Body Slam, Take Down, Extreme Speed, Hold Back
> * Rank 3: Mega Kick, Facade, Retaliate, Bide

Current:

> (absent)

### Feature: Survivalist / Default / Natural Fighter

Old document: line 911 (Survivalist).

**Effect**

Old:

> You and your Pokémon become adept at using the environment to your advantage in battle. You or your Pokémon may activate Natural Fighter as a Standard Action to use one of the Moves below corresponding to the current terrain. Whenever you or your Pokémon use a damaging Move this way, it may be either Physical or Special, adding the appropriate Attack stat. You and your Pokémon must still follow all Frequency limitations for the Move.
> * Grassland: Grass Whistle or Cotton Spore
> * Forest: Aromatherapy or Grass Knot
> * Wetlands: Mud Slap or Mud Sport
> * Ocean: Aqua Ring or Water Sport
> * Tundra: Haze or Icy Wind
> * Mountain: Smack Down or Stealth Rock
> * Cave: 	Astonish or Covet
> * Urban: 	Spikes or Pay Day
> * Desert: Sand Attack or Sand Tomb

Current:

> You and your Pokémon become adept at using the environment to your advantage in battle. You or your Pokémon may activate Natural Fighter as a Standard Action to use one of the Moves below corresponding to the current terrain. Whenever you or your Pokémon use a damaging Move this way, it may be either Physical or Special, adding the appropriate Attack stat. You and your Pokémon must still follow all Frequency limitations for the Move.
> » Grassland: Grass Whistle or Cotton Spore
> » Forest: Aromatherapy or Grass Knot
> » Wetlands: Mud-Slap or Mud Sport
> » Ocean: Aqua Ring or Water Sport
> » Tundra: Haze or Icy Wind
> » Mountain: Smack Down or Stealth Rock
> » Cave: Astonish or Covet
> » Urban: Spikes or Pay Day
> » Desert: Sand Attack or Sand Tomb

### Feature: Survivalist / Default / Terrain Talent

Old document: line 950 (Survivalist).

**Tags**

Old:

> [Ranked 2] [+HP]

Current:

> [+HP]

**Note**

Old:

> (absent)

Current:

> You do not have to be in the corresponding terrain to take advantage of Terrain Talents! They work everywhere.

### Feature: Survivalist / Default / Adaptive Geography

Old document: line 957 (Survivalist).

**Effect**

Old:

> The triggering target takes their turn as if they were in a terrain adjacent to the terrain they are in on the following graphic. For example, if you are standing in Wetlands terrain, you may act as if you are standing in Forest or Ocean Terrain. This affects Survivalist Features, Naturewalk Capabilities, Moves with the Environ Keyword, etc.
> Grassland > Forest > Wetlands > Ocean > Tundra > Mountain > Cave > Urban > Desert > Grassland
> Terrain Talents

Current:

> The triggering target takes their turn as if they were in a terrain adjacent to the terrain they are in on the following graphic. For example, if you are standing in Wetlands terrain, you may act as if you are standing in Forest or Ocean Terrain. This affects Survivalist Features, Naturewalk Capabilities, Moves with the Environ Keyword, etc.
> <img src="/ptu/data/feature_survivalist_adaptive_geography.png">

### Feature: Survivalist / Default / Terrain Talents / Arctic Pilgrim – Tundra Terrain

Old document: line 973 (Survivalist).

**Effect**

Old:

> Neither deep snow nor slippery ice can deter you. You are immune to the effects of Hail and to the Frozen condition, and gain 5 Damage Reduction against Ice Type attacks.

Current:

> Neither deep slow nor slippery ice can deter you. You are immune to the effects of Hail and to the Frozen condition, and gain 5 Damage Reduction against Ice-Type attacks.

### Feature: Survivalist / Default / Terrain Talents / Dune Walker – Desert Terrain

Old document: line 977 (Survivalist).

**Effect**

Old:

> Your long hours in the unforgiving desert have made you inured to sand and heat. You're immune to the effects of Sandstorm, Sand-Attack, and Sand Tomb, and you gain 5 Damage Reduction against Fire-Type attacks.

Current:

> Your long hours in the unforgiving desert have made you inured to sand and heat. You're immune to the effects of Sandstorm, Sand Attack, and Sand Tomb, and you gain 5 Damage Reduction against Fire-Type attacks.

### Feature: Commander / Default / Battle Conductor

Old document: line 1011 (Commander).

**Prerequisites**

Old:

> Commander, Expert Command
> Special – Free Action

Current:

> Commander, Expert Command

**Frequency**

Old:

> (absent)

Current:

> Special — Free Action

### Feature: Commander / Default / Tip the Scales

Old document: line 1018 (Commander).

**Frequency**

Old:

> Scene x2 – Swift Action

Current:

> 2 AP — Swift Action

### Feature: Style Expert / Beauty / Style Expert

Old document: line 1026 (Style Expert).

**Prerequisites**

Old:

> 3 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> 3 Pokémon with 3d6 in their Beauty Stat from Poffins

**Prerequisites (alternative)**

Old:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in their Beauty Stat from Poffins

**Effect**

Old:

> Your Pokémon gain +2d6 to your chosen Contest Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match your chosen Contest Stat. When your Pokémon uses a non-damaging attack that matches your chosen Contest Stat, it gains a +1 bonus to its Evasion for one full round.

Current:

> Your Pokémon gain +2d6 to their Beauty Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match Beauty Stat. When your Pokémon uses a non-damaging attack that matches your Beauty Stat, it gains a +1 bonus to its Evasion for one full round.

**Note**

Old:

> When you take Style Expert, choose from Beauty, Cool, Cute, Smart, or Tough. This becomes your Chosen Contest Stat. You may take Style Expert multiple times, each time choosing a different Contest Stat. You gain a different Stat Tag depending on your chosen Contest Stat. As a reminder, Beauty corresponds to Special Attack, Cool corresponds to Attack, Cute corresponds to Speed, Smart corresponds to Special Defense, and Tough corresponds to Defense.

Current:

> (absent)

### Feature: Style Expert / Cool / Style Expert

Old document: line 1026 (Style Expert).

**Prerequisites**

Old:

> 3 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> 3 Pokémon with 3d6 in their Cool Stat from Poffins

**Prerequisites (alternative)**

Old:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in their Cool Stat from Poffins

**Effect**

Old:

> Your Pokémon gain +2d6 to your chosen Contest Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match your chosen Contest Stat. When your Pokémon uses a non-damaging attack that matches your chosen Contest Stat, it gains a +1 bonus to its Evasion for one full round.

Current:

> Your Pokémon gain +2d6 to their Cool Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match Cool Stat. When your Pokémon uses a non-damaging attack that matches your Cool Stat, it gains a +1 bonus to its Evasion for one full round.

**Note**

Old:

> When you take Style Expert, choose from Beauty, Cool, Cute, Smart, or Tough. This becomes your Chosen Contest Stat. You may take Style Expert multiple times, each time choosing a different Contest Stat. You gain a different Stat Tag depending on your chosen Contest Stat. As a reminder, Beauty corresponds to Special Attack, Cool corresponds to Attack, Cute corresponds to Speed, Smart corresponds to Special Defense, and Tough corresponds to Defense.

Current:

> (absent)

### Feature: Style Expert / Cute / Style Expert

Old document: line 1026 (Style Expert).

**Prerequisites**

Old:

> 3 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> 3 Pokémon with 3d6 in their Cute Stat from Poffins

**Prerequisites (alternative)**

Old:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in their Cute Stat from Poffins

**Effect**

Old:

> Your Pokémon gain +2d6 to your chosen Contest Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match your chosen Contest Stat. When your Pokémon uses a non-damaging attack that matches your chosen Contest Stat, it gains a +1 bonus to its Evasion for one full round.

Current:

> Your Pokémon gain +2d6 to their Cute Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match Cute Stat. When your Pokémon uses a non-damaging attack that matches your Cute Stat, it gains a +1 bonus to its Evasion for one full round.

**Note**

Old:

> When you take Style Expert, choose from Beauty, Cool, Cute, Smart, or Tough. This becomes your Chosen Contest Stat. You may take Style Expert multiple times, each time choosing a different Contest Stat. You gain a different Stat Tag depending on your chosen Contest Stat. As a reminder, Beauty corresponds to Special Attack, Cool corresponds to Attack, Cute corresponds to Speed, Smart corresponds to Special Defense, and Tough corresponds to Defense.

Current:

> (absent)

### Feature: Style Expert / Smart / Style Expert

Old document: line 1026 (Style Expert).

**Prerequisites**

Old:

> 3 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> 3 Pokémon with 3d6 in their Smart Stat from Poffins

**Prerequisites (alternative)**

Old:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in their Smart Stat from Poffins

**Effect**

Old:

> Your Pokémon gain +2d6 to your chosen Contest Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match your chosen Contest Stat. When your Pokémon uses a non-damaging attack that matches your chosen Contest Stat, it gains a +1 bonus to its Evasion for one full round.

Current:

> Your Pokémon gain +2d6 to their Smart Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match Smart Stat. When your Pokémon uses a non-damaging attack that matches your Smart Stat, it gains a +1 bonus to its Evasion for one full round.

**Note**

Old:

> When you take Style Expert, choose from Beauty, Cool, Cute, Smart, or Tough. This becomes your Chosen Contest Stat. You may take Style Expert multiple times, each time choosing a different Contest Stat. You gain a different Stat Tag depending on your chosen Contest Stat. As a reminder, Beauty corresponds to Special Attack, Cool corresponds to Attack, Cute corresponds to Speed, Smart corresponds to Special Defense, and Tough corresponds to Defense.

Current:

> (absent)

### Feature: Style Expert / Tough / Style Expert

Old document: line 1026 (Style Expert).

**Prerequisites**

Old:

> 3 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> 3 Pokémon with 3d6 in their Tough Stat from Poffins

**Prerequisites (alternative)**

Old:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in a specific certain Contest Stat from Poffins

Current:

> Fashionista or Coordinator, 1 Pokémon with 3d6 in their Tough Stat from Poffins

**Effect**

Old:

> Your Pokémon gain +2d6 to your chosen Contest Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match your chosen Contest Stat. When your Pokémon uses a non-damaging attack that matches your chosen Contest Stat, it gains a +1 bonus to its Evasion for one full round.

Current:

> Your Pokémon gain +2d6 to their Tough Stat. These dice are counted as if coming from Poffins. Your Pokémon gain a +5 bonus to damage with attacks that match Tough Stat. When your Pokémon uses a non-damaging attack that matches your Tough Stat, it gains a +1 bonus to its Evasion for one full round.

**Note**

Old:

> When you take Style Expert, choose from Beauty, Cool, Cute, Smart, or Tough. This becomes your Chosen Contest Stat. You may take Style Expert multiple times, each time choosing a different Contest Stat. You gain a different Stat Tag depending on your chosen Contest Stat. As a reminder, Beauty corresponds to Special Attack, Cool corresponds to Attack, Cute corresponds to Speed, Smart corresponds to Special Defense, and Tough corresponds to Defense.

Current:

> (absent)

### Feature: Style Expert / Beauty / Style Flourish

Old document: line 1035 (Style Expert).

**Prerequisites**

Old:

> 3 Style Expert Features

Current:

> 3 Style Expert (Beauty) Features

**Trigger**

Old:

> Your Pokémon uses a Move of your Chosen Type

Current:

> Your Pokémon uses a Beauty Move

**Battle Effect**

Old:

> Your Pokémon gains +1 CS in the Stat corresponding to your chosen Contest Type, after the Move or any effects have been resolved.

Current:

> The target gains +1 CS to their Special Attack, after the Move and all effects have been resolved. This may only affect a target once per Scene.

### Feature: Style Expert / Cool / Style Flourish

Old document: line 1035 (Style Expert).

**Prerequisites**

Old:

> 3 Style Expert Features

Current:

> 3 Style Expert (Cool) Features

**Trigger**

Old:

> Your Pokémon uses a Move of your Chosen Type

Current:

> Your Pokémon uses a Cool Move

**Battle Effect**

Old:

> Your Pokémon gains +1 CS in the Stat corresponding to your chosen Contest Type, after the Move or any effects have been resolved.

Current:

> The target gains +1 CS to their Attack, after the Move and all effects have been resolved. This may only affect a target once per Scene.

### Feature: Style Expert / Cute / Style Flourish

Old document: line 1035 (Style Expert).

**Prerequisites**

Old:

> 3 Style Expert Features

Current:

> 3 Style Expert (Cute) Features

**Trigger**

Old:

> Your Pokémon uses a Move of your Chosen Type

Current:

> Your Pokémon uses a Cute Move

**Battle Effect**

Old:

> Your Pokémon gains +1 CS in the Stat corresponding to your chosen Contest Type, after the Move or any effects have been resolved.

Current:

> The target gains +1 CS to their Speed, after the Move and all effects have been resolved. This may only affect a target once per Scene.

### Feature: Style Expert / Smart / Style Flourish

Old document: line 1035 (Style Expert).

**Prerequisites**

Old:

> 3 Style Expert Features

Current:

> 3 Style Expert (Smart) Features

**Trigger**

Old:

> Your Pokémon uses a Move of your Chosen Type

Current:

> Your Pokémon uses a Smart Move

**Battle Effect**

Old:

> Your Pokémon gains +1 CS in the Stat corresponding to your chosen Contest Type, after the Move or any effects have been resolved.

Current:

> The target gains +1 CS to their Special Defense, after the Move and all effects have been resolved. This may only affect a target once per Scene.

### Feature: Style Expert / Tough / Style Flourish

Old document: line 1035 (Style Expert).

**Prerequisites**

Old:

> 3 Style Expert Features

Current:

> 3 Style Expert (Tough) Features

**Trigger**

Old:

> Your Pokémon uses a Move of your Chosen Type

Current:

> Your Pokémon uses a Tough Move

**Battle Effect**

Old:

> Your Pokémon gains +1 CS in the Stat corresponding to your chosen Contest Type, after the Move or any effects have been resolved.

Current:

> The target gains +1 CS to their Defense, after the Move and all effects have been resolved. This may only affect a target once per Scene.

### Feature: Style Expert / Beauty / Style Entrainment

Old document: line 1043 (Style Expert).

**Prerequisites**

Old:

> 4 Style Expert Features

Current:

> 4 Style Expert (Beauty) Features

**Effect**

Old:

> Your Pokémon gains one of the following Abilities corresponding to your chosen Contest Stat for the rest of the Scene. Style Entrainment may only grant one Ability at a time. If it is used a second time, it replaces the first granted Ability.
> * Beauty gives Gentle Vibe or Serene Grace
> * Cool gives Defiant or Sniper
> * Cute gives Cute Charm or Cute Tears
> * Smart gives Analytic or Anticipation
> * Tough gives Sturdy or Intimidate

Current:

> Your Pokémon gains either Gentle Vibe or Serene Grace for the rest of the Scene, even if it is switched out. Style Entrainment may only grant one Ability to a Pokémon at a time. If it is used a second time on the same target, it replaces the first granted Ability.

### Feature: Style Expert / Cool / Style Entrainment

Old document: line 1043 (Style Expert).

**Prerequisites**

Old:

> 4 Style Expert Features

Current:

> 4 Style Expert (Cool) Features

**Effect**

Old:

> Your Pokémon gains one of the following Abilities corresponding to your chosen Contest Stat for the rest of the Scene. Style Entrainment may only grant one Ability at a time. If it is used a second time, it replaces the first granted Ability.
> * Beauty gives Gentle Vibe or Serene Grace
> * Cool gives Defiant or Sniper
> * Cute gives Cute Charm or Cute Tears
> * Smart gives Analytic or Anticipation
> * Tough gives Sturdy or Intimidate

Current:

> Your Pokémon gains either Defiant or Sniper for the rest of the Scene, even if it is switched out. Style Entrainment may only grant one Ability to a Pokémon at a time. If it is used a second time on the same target, it replaces the first granted Ability.

### Feature: Style Expert / Cute / Style Entrainment

Old document: line 1043 (Style Expert).

**Prerequisites**

Old:

> 4 Style Expert Features

Current:

> 4 Style Expert (Cute) Features

**Effect**

Old:

> Your Pokémon gains one of the following Abilities corresponding to your chosen Contest Stat for the rest of the Scene. Style Entrainment may only grant one Ability at a time. If it is used a second time, it replaces the first granted Ability.
> * Beauty gives Gentle Vibe or Serene Grace
> * Cool gives Defiant or Sniper
> * Cute gives Cute Charm or Cute Tears
> * Smart gives Analytic or Anticipation
> * Tough gives Sturdy or Intimidate

Current:

> Your Pokémon gains either Cute Charm or Cute Tears for the rest of the Scene, even if it is switched out. Style Entrainment may only grant one Ability to a Pokémon at a time. If it is used a second time on the same target, it replaces the first granted Ability.

### Feature: Style Expert / Smart / Style Entrainment

Old document: line 1043 (Style Expert).

**Prerequisites**

Old:

> 4 Style Expert Features

Current:

> 4 Style Expert (Smart) Features

**Effect**

Old:

> Your Pokémon gains one of the following Abilities corresponding to your chosen Contest Stat for the rest of the Scene. Style Entrainment may only grant one Ability at a time. If it is used a second time, it replaces the first granted Ability.
> * Beauty gives Gentle Vibe or Serene Grace
> * Cool gives Defiant or Sniper
> * Cute gives Cute Charm or Cute Tears
> * Smart gives Analytic or Anticipation
> * Tough gives Sturdy or Intimidate

Current:

> Your Pokémon gains either Analytic or Anticipation for the rest of the Scene, even if it is switched out. Style Entrainment may only grant one Ability to a Pokémon at a time. If it is used a second time on the same target, it replaces the first granted Ability.

### Feature: Style Expert / Tough / Style Entrainment

Old document: line 1043 (Style Expert).

**Prerequisites**

Old:

> 4 Style Expert Features

Current:

> 4 Style Expert (Tough) Features

**Effect**

Old:

> Your Pokémon gains one of the following Abilities corresponding to your chosen Contest Stat for the rest of the Scene. Style Entrainment may only grant one Ability at a time. If it is used a second time, it replaces the first granted Ability.
> * Beauty gives Gentle Vibe or Serene Grace
> * Cool gives Defiant or Sniper
> * Cute gives Cute Charm or Cute Tears
> * Smart gives Analytic or Anticipation
> * Tough gives Sturdy or Intimidate

Current:

> Your Pokémon gains either Sturdy or Intimidate for the rest of the Scene, even if it is switched out. Style Entrainment may only grant one Ability to a Pokémon at a time. If it is used a second time on the same target, it replaces the first granted Ability.

### Feature: Style Expert / Beauty / Beautiful Ballet

Old document: line 1056 (Style Expert).

**Rank 1 Prerequisites**

Old:

> Style Expert, Beauty as Chosen Stat, Novice Intuition

Current:

> Style Expert (Beauty), Novice Intuition

### Feature: Style Expert / Beauty / Fabulous Max

Old document: line 1066 (Style Expert).

**Contest Effect**

Old:

> Treat the Move as if it were one step more aligned with the Contest Type. If the Move would be opposing the Contest Type, it is instead neutral. If it is neutral, it is instead matching. You may activate this effect only once per Contest.

Current:

> In Contests: Treat the Move as if it were one step more aligned with the Contest Type. If the Move would be opposing the Contest Type, it is instead neutral. If it is neutral, it is instead matching. You may activate this effect only once per Contest.

**Battle Effect**

Old:

> The move gains the keyword Burst 1 if Melee, or Blast 2 if ranged. If the move is already a Burst, Blast, or Cone, increase the size of the Move's Range by 1. This does not cause a target to be hit multiple times.

Current:

> The move gains the keyword Burst 1 if Melee, or Blast 2 if ranged. If the move is already a Burst, Blast, or Cone, increase the size of the Move's Range by 1. This does not cause a target to be hit multiple times. You may activate Fabulous Max only once per Pokémon per Scene.

### Feature: Style Expert / Cool / Cool Conduct

Old document: line 1079 (Style Expert).

**Rank 1 Prerequisites**

Old:

> Style Expert, Cool as Chosen Stat, Novice Command

Current:

> Style Expert (Cool), Novice Command

### Feature: Style Expert / Cool / Action Hero Stunt

Old document: line 1096 (Style Expert).

**Frequency**

Old:

> Daily x3 – Free Action

Current:

> Daily x2 — Free Action

### Feature: Style Expert / Cute / Cute Cuddle

Old document: line 1103 (Style Expert).

**Rank 1 Prerequisites**

Old:

> Style Expert, Cute as Chosen Stat, Novice Charm

Current:

> Style Expert (Cute), Novice Charm

### Feature: Style Expert / Smart / Smart Scheme

Old document: line 1126 (Style Expert).

**Rank 1 Prerequisites**

Old:

> Style Expert, Smart as Chosen Stat, Novice Guile

Current:

> Style Expert (Smart), Novice Guile

### Feature: Style Expert / Smart / Calculated Assault

Old document: line 1136 (Style Expert).

**Trigger**

Old:

> Your Pokémon use a Smart-Type Move

Current:

> Your Pokémon uses a Smart-Type Move

### Feature: Style Expert / Smart / Learn From Your Mistakes

Old document: line 1143 (Style Expert).

**Trigger**

Old:

> Your Pokémon fails a Skill Check, or misses with an attack

Current:

> Your Pokémon fails a Skill Check.

**Effect**

Old:

> Your Pokémon may re-roll the Skill Check or Accuracy check with a Bonus equal to its number of Smart Dice from Poffins. Learn From Your Mistakes may only be used once per Scene.

Current:

> Your Pokémon may re-roll the Skill Check with a Bonus equal to its number of Smart Dice from Poffins.

### Feature: Style Expert / Tough / Tough Tumble

Old document: line 1149 (Style Expert).

**Rank 1 Prerequisites**

Old:

> Style Expert, Tough as Chosen Stat, Novice Intimidate

Current:

> Style Expert (Tough), Novice Intimidate

### Feature: Sage / Default / Sage's Benediction

Old document: line 1194 (Sage).

**Trigger**

Old:

> An ally activates one of your Moves with the Blessing Keyword.

Current:

> (absent)

**Target**

Old:

> (absent)

Current:

> An ally activates one of your Moves with the Blessing Keyword.

### Feature: Ninja / Default / Ninja's Arsenal

Old document: line 1235 (Ninja).

**Effect**

Old:

> You may craft an Antidote, Smoke Ball, Caltrops, or Toxic Caltrops for $100. You are treated as if you know the Moves Smokescreen, Spikes, and Toxic Spikes for any Features or Prerequisites.

Current:

> You may craft an Antidote, Smoke Ball, Caltrops, or Toxic Caltrops for ₽100. You are treated as if you know the Moves Smokescreen, Spikes, and Toxic Spikes for any Features or Prerequisites.

### Feature: Ninja / Default / Weightless Step

Old document: line 1260 (Ninja).

**Prerequisites**

Old:

> Ninja, Adept Stealth

Current:

> Ninja, Expert Stealth

### Feature: Oracle / Default / Divination / Augury

Old document: line 1286 (Oracle).

**Effect**

Old:

> The user has a vision, dream, or similar that may depict past, present, or future events. The clarity of the dream may vary, as well as the user’s ability to remember it. See the next page for more details.

Current:

> The user has a vision, dream, or similar that may depict past, present, or future events. The clarity of the dream may vary, as well as the user's ability to remember it. See the next page for more details (p.187).

### Feature: Oracle / Default / Divination / Scrying

Old document: line 1288 (Oracle).

**Effect**

Old:

> You see visions of what has happened to the target over the last 24 hours. The images may be jumbled or unclear, to the discretion of your GM. See the next page for more details.

Current:

> You see visions of what has happened to the target over the last 24 hours. The images may be jumbled or unclear, to the discretion of your GM. See the next page for more details (p.187).

### Feature: Oracle / Default / Two-Second Preview

Old document: line 1309 (Oracle).

**Tags**

Old:

> [+Special Defense] [Gift]

Current:

> [Ranked 2][+Special Defense][Gift]

### Feature: Earth Shaker / Default / Earth Shaker

Old document: line 1327 (Earth Shaker).

**Effect**

Old:

> Choose two of Bulldoze, Mud Shot, Mud-Slap, or Sand-Attack. You learn the chosen Moves.

Current:

> Choose two of Bulldoze, Mud Shot, Mud-Slap, or Sand Attack. You learn the chosen Moves.

### Feature: Earth Shaker / Default / Earth Mother's Blessing

Old document: line 1339 (Earth Shaker).

**Rank 1 Prerequisites**

Old:

> Adept Focus or Intuition

Current:

> Earth Shaker, Adept Focus or Intuition

### Feature: Earth Shaker / Default / Tectonic Shift

Old document: line 1365 (Earth Shaker).

**Prerequisites**

Old:

> Ground Out, Master Focus or Intuition

Current:

> Ground Out, Master Intuition or Master Focus

### Feature: Marksman / Default / Aiming Down The Sights

Old document: line 1426 (Marksman).

**Effect**

Old:

> Your next Weapon Attack with a ranged Weapon gains +2 to its Accuracy Roll and Critical Hit Range. This effect lasts until used or until the start of your next turn.

Current:

> Your next Weapon Attack with a long-range Weapon gains +2 to its Accuracy Roll and Critical Hit Range. This effect lasts until used or until the start of your next turn.

### Feature: Marksman / Default / Dead-Eye Shot

Old document: line 1457 (Marksman).

**Frequency**

Old:

> Scene x2 – Standard, Priority

Current:

> Scene x2 — Standard Action, Priority

### Feature: Rune Master / Default / Rewrite

Old document: line 1471 (Rune Master).

**Target**

Old:

> Self, or a willing Pokémon with Hidden Power

Current:

> Self or a willing Pokémon with Hidden Power.

### Feature: Rune Master / Default / Ley Lines

Old document: line 1514 (Rune Master).

**Target**

Old:

> 2 or more squares that contain Glyphs within X meters of you

Current:

> (absent)

**Trigger**

Old:

> (absent)

Current:

> 2 or more squares that contain Glyphs within X meters of you

### Feature: Arcanist / Default / Signature Manipulations

Old document: line 1546 (Arcanist).

**Rank 2 Prerequisites**

Old:

> Authentic Taumaturgy

Current:

> Authentic Thaumaturgy

### Feature: Arcanist / Default / Soul Investment

Old document: line 1562 (Arcanist).

**Tags**

Old:

> [+Special Attack] [Weapon]

Current:

> [+Special Attack]

### Feature: Shade Caller / Default / Shade Caller

Old document: line 1600 (Shade Caller).

**Effect**

Old:

> You learn the Moves Faint Attack and Snarl.

Current:

> You learn the Moves Feint Attack and Snarl.

### Feature: Shade Caller / Default / Sharpen Shadows

Old document: line 1624 (Shade Caller).

**Effect**

Old:

> You learn the Moves Dark Pulse and Night Slash.

Current:

> You learn Dark Pulse and Night Slash

### Feature: Shade Caller / Default / Heart of Darkness

Old document: line 1630 (Shade Caller).

**Effect**

Old:

> You learn the Moves Night Daze and Punishment.

Current:

> You learn Night Daze and Punishment

### Feature: Apparition / Default / Shadow Arms

Old document: line 1650 (Apparition).

**Effect**

Old:

> You learn the Moves Shadow Punch and Shadow Sneak. You may use these Moves as Weapon Attacks when wielding Melee Weapons.

Current:

> You learn the Moves Shadow Punch and Shadow Sneak. You may use these as Weapon Attacks when wielding Melee Weapons.

### Feature: Apparition / Default / Haunted Wounds

Old document: line 1681 (Apparition).

**Trigger**

Old:

> You hit with an Apparition Move or Ghost Typed Weapon Attack

Current:

> You hit with an Apparition Move or Ghost-Typed Weapon Attack

### Edge: Expanded Repertoire

Old document: line 1839 (New/Altered Edges).

**Effect**

Old:

> Choose one Adept Weapon or Arcane Weapon Move of your choice. You may use this Move as a Weapon Move when wielding an appropriate Weapon.(Yes, you may choose an Arcane Weapon Move even if you qualified for the Edge with Combat, and vice-versa, but you must still have the right Weapon Type to use it)

Current:

> Choose one Adept Weapon or Novice Arcane Weapon Move of your choice. You may use this Move as a Weapon Move when wielding an appropriate Weapon. (Yes, you may choose an Arcane Weapon Move even if you qualified for the Edge with Combat, and vice-versa, but you must still have the right Weapon Type to use it.).

### Edge: Bare Necessities

Old document: line 1843 (New/Altered Edges).

**Prerequisites**

Old:

> Novice Tech Education or Novice Survival

Current:

> Novice Technology Education or Novice Survival

### Feature: General / Default / Ravager Orders / Strike There!

Old document: line 1892 (New/Altered General Features).

**Effect**

Old:

> The target's next damaging attack leaves all Legal Targets Vulnerable for one Round, and deals damage as if it were one step less Resisted, to a maximum of Neutral damage. If the attack deals Super-Effective Damage to all Legal Targets, one Legal Target of the attack is Flinched.
> (Note: This is a replacement for Strike Again!)

Current:

> The target's next damaging attack leaves all Legal Targets Vulnerable for one Round, and deals damage as if it were one step less Resisted, to a maximum of Neutral damage. If the attack deals Super-Effective Damage to all Legal Targets, one Legal Target of the attack is Flinched.

### Feature: General / Default / Walk It Off

Old document: line 1921 (New/Altered General Features).

**Frequency**

Old:

> Daily – Standard Action

Current:

> Daily — Extended Action

**Effect**

Old:

> You may remove one Injury from yourself, and regain 1/4th of your maximum Hit Points. This Injury removal doesn't count against the natural healing limit on Injuries each day. Use of Walk It Off counts as Taking A Breather for any Features, Abilities, and Moves(but not Status Afflictions or other conditions).

Current:

> Remove one Injury from yourself and regain 1/4th of your maximum Hit Points. This Injury removal doesn't count against the natural healing limit on Injuries each day.

## Same after normalization

- Feature: Miasmic / Default / Corrupt Blood (old line 11)
- Feature: Cheerleader / Default / Cheerleader (old line 102)
- Feature: Cheerleader / Default / Moment of Action (old line 109)
- Feature: Cheerleader / Default / Cheers (old line 116)
- Feature: Cheerleader / Default / Inspirational Support (old line 122)
- Feature: Cheerleader / Default / Bring it On! (old line 129)
- Feature: Cheerleader / Default / Go, Fight, Win! (old line 138)
- Feature: Cheerleader / Default / Keep Fighting! (old line 148)
- Feature: Enduring Soul / Default / Enduring Soul (old line 156)
- Feature: Enduring Soul / Default / Staying Power (old line 162)
- Feature: Enduring Soul / Default / Shrug Off (old line 170)
- Feature: Enduring Soul / Default / Awareness (old line 178)
- Feature: Enduring Soul / Default / Resilience (old line 184)
- Feature: Enduring Soul / Default / Not Yet! (old line 191)
- Feature: Researcher / Occultism / Psionic Analysis (old line 241)
- Feature: Researcher / Occultism / Mental Resistance (old line 253)
- Feature: Researcher / Artificer / Rainbow Light (old line 287)
- Feature: Researcher / Artificer / Fistful of Force (old line 293)
- Feature: Researcher / Paleontology / Primordial Power (old line 318)
- Feature: Researcher / Paleontology / Prehistoric Bond (old line 324)
- Feature: Researcher / Pokémon Caretaking / Re-Balancing (old line 366)
- Feature: Chronicler / Default / Chronicler (old line 374)
- Feature: Chronicler / Default / Archive Tutor (old line 392)
- Feature: Chronicler / Default / Targeted Profiling (old line 398)
- Feature: Chronicler / Default / Observation Party (old line 405)
- Feature: Chronicler / Default / Cinematic Analysis (old line 411)
- Feature: Fashionista / Default / Fashionista (old line 423)
- Feature: Fashionista / Default / Accessorize (old line 444)
- Feature: Fashionista / Default / Parfumier (old line 450)
- Feature: Fashionista / Default / Versatile Wardrobe (old line 456)
- Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Adorable Fashion (old line 487)
- Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Elegant Fashion (old line 491)
- Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Rad Fashion (old line 495)
- Feature: Fashionista / Default / Fashionista Recipes / Fashionista Recipes / Basic Fashion / Rough Fashion (old line 499)
- Feature: Coordinator / Default / Coordinator (old line 521)
- Feature: Coordinator / Default / Decisive Director (old line 527)
- Feature: Coordinator / Default / Innovation (old line 535)
- Feature: Coordinator / Default / Nuanced Performance (old line 542)
- Feature: Coordinator / Default / Flexible Preparations (old line 550)
- Feature: Coordinator / Default / Peerless Elegance (old line 557)
- Feature: Coordinator / Default / Innovation Moves / Template #1 (old line 571)
- Feature: Coordinator / Default / Innovation Moves / Template #2 (old line 586)
- Feature: Coordinator / Default / Innovation Moves / Template #4 (old line 603)
- Feature: Rider / Default / Rider (old line 613)
- Feature: Rider / Default / Ramming Speed (old line 619)
- Feature: Rider / Default / Conqueror's March (old line 626)
- Feature: Rider / Default / Ride as One (old line 633)
- Feature: Rider / Default / Lean In (old line 639)
- Feature: Rider / Default / Cavalier's Reprisal (old line 647)
- Feature: Rider / Default / Overrun (old line 654)
- Feature: Juggler / Default / Juggler (old line 663)
- Feature: Juggler / Default / Bounce Shot (old line 669)
- Feature: Juggler / Default / Round Trip (old line 683)
- Feature: Juggler / Default / Tag In (old line 690)
- Feature: Juggler / Default / Emergency Release (old line 697)
- Feature: Juggler / Default / First Blood (old line 704)
- Feature: Athlete / Default / Training Regime (old line 803)
- Feature: Athlete / Default / Coaching (old line 815)
- Feature: Athlete / Default / Adrenaline Rush (old line 827)
- Feature: Roughneck / Default / Roughneck (old line 849)
- Feature: Roughneck / Default / Menace (old line 856)
- Feature: Roughneck / Default / Mettle (old line 863)
- Feature: Roughneck / Default / Malice (old line 870)
- Feature: Roughneck / Default / Fearsome Display (old line 876)
- Feature: Roughneck / Default / Cruel Gaze (old line 891)
- Feature: Roughneck / Default / Tough as Nails (old line 897)
- Feature: Survivalist / Default / Survivalist (old line 905)
- Feature: Survivalist / Default / Trapper (old line 927)
- Feature: Survivalist / Default / Wilderness Guide (old line 938)
- Feature: Survivalist / Default / Terrain Talents / Plains Runner – Grassland Terrain (old line 968)
- Feature: Survivalist / Default / Terrain Talents / Forest Ranger – Forest Terrain (old line 970)
- Feature: Survivalist / Default / Terrain Talents / Marsh Stomper – Wetland Terrain (old line 971)
- Feature: Survivalist / Default / Terrain Talents / Deep Diver – Ocean Terrain (old line 972)
- Feature: Survivalist / Default / Terrain Talents / Surefooted – Mountain Terrain (old line 974)
- Feature: Survivalist / Default / Terrain Talents / Cave Dweller – Cave Terrain (old line 975)
- Feature: Survivalist / Default / Terrain Talents / Traceur – Urban Terrain (old line 976)
- Feature: Commander / Default / Commander (old line 981)
- Feature: Commander / Default / Mobilize (old line 987)
- Feature: Commander / Default / Scheme Twist (old line 994)
- Feature: Commander / Default / Complex Orders (old line 999)
- Feature: Commander / Default / Leadership (old line 1005)
- Feature: Style Expert / Beauty / Enticing Beauty (old line 1073)
- Feature: Style Expert / Cool / Rule of Cool (old line 1089)
- Feature: Style Expert / Cute / Gleeful Steps (old line 1113)
- Feature: Style Expert / Cute / Let's Be Friends! (old line 1120)
- Feature: Style Expert / Tough / Macho Charge (old line 1159)
- Feature: Style Expert / Tough / Endurance (old line 1166)
- Feature: Sage / Default / Sage (old line 1174)
- Feature: Sage / Default / Sacred Shield (old line 1182)
- Feature: Sage / Default / Mystic Defense (old line 1188)
- Feature: Sage / Default / Mountain of Faith (old line 1206)
- Feature: Sage / Default / Highly Responsive to Prayers (old line 1212)
- Feature: Sage / Default / Divine Wind (old line 1219)
- Feature: Ninja / Default / Ninja (old line 1228)
- Feature: Ninja / Default / Poison Weapons (old line 1240)
- Feature: Ninja / Default / Genjutsu (old line 1246)
- Feature: Ninja / Default / Utility Drop (old line 1253)
- Feature: Ninja / Default / Kinjutsu (old line 1266)
- Feature: Oracle / Default / Oracle (old line 1274)
- Feature: Oracle / Default / Divination (old line 1280)
- Feature: Oracle / Default / Unveiled Sight (old line 1290)
- Feature: Oracle / Default / Small Prophecies (old line 1296)
- Feature: Oracle / Default / Mark of Vision (old line 1302)
- Feature: Oracle / Default / Prescience (old line 1316)
- Feature: Earth Shaker / Default / Earthen Bond (old line 1333)
- Feature: Earth Shaker / Default / Wall of Earth (old line 1346)
- Feature: Earth Shaker / Default / Ground Out (old line 1352)
- Feature: Earth Shaker / Default / Earthshifter (old line 1358)
- Feature: Stone Warrior / Default / Stone Warrior (old line 1377)
- Feature: Stone Warrior / Default / Stone Stance (old line 1383)
- Feature: Stone Warrior / Default / Rock Power (old line 1393)
- Feature: Stone Warrior / Default / Shards of Stone (old line 1400)
- Feature: Stone Warrior / Default / Stone Cold Finish (old line 1406)
- Feature: Stone Warrior / Default / Stone Stance Mastery (old line 1412)
- Feature: Marksman / Default / Marksman (old line 1420)
- Feature: Marksman / Default / Double Shot (old line 1432)
- Feature: Marksman / Default / Overwatch (old line 1438)
- Feature: Marksman / Default / Clear Shot (old line 1444)
- Feature: Marksman / Default / Crippling Shot (old line 1451)
- Feature: Rune Master / Default / Rune Master (old line 1465)
- Feature: Rune Master / Default / Glyph (old line 1478)
- Feature: Rune Master / Default / Words of Power (old line 1485)
- Feature: Rune Master / Default / Alarm Runes (old line 1493)
- Feature: Rune Master / Default / Explosive Runes (old line 1500)
- Feature: Rune Master / Default / Unlocked Potential (old line 1507)
- Feature: Arcanist / Default / Arcanist (old line 1523)
- Feature: Arcanist / Default / Metamagic (old line 1532)
- Feature: Arcanist / Default / Authentic Thaumaturgy (old line 1539)
- Feature: Arcanist / Default / Recoup Energy (old line 1555)
- Feature: Arcanist / Default / Power Manipulations / Rank 1 Power Manipulations / Energy Finesse (old line 1569)
- Feature: Arcanist / Default / Power Manipulations / Rank 1 Power Manipulations / Warp Energy (old line 1574)
- Feature: Arcanist / Default / Power Manipulations / Rank 1 Power Manipulations / Directed Barrier (old line 1578)
- Feature: Arcanist / Default / Power Manipulations / Rank 1 Power Manipulations / Power Overdrive (old line 1581)
- Feature: Arcanist / Default / Power Manipulations / Rank 2 Power Manipulations / Berserk Blow (old line 1584)
- Feature: Arcanist / Default / Power Manipulations / Rank 2 Power Manipulations / Energy Link (old line 1589)
- Feature: Arcanist / Default / Power Manipulations / Rank 2 Power Manipulations / Enlarged Power (old line 1592)
- Feature: Arcanist / Default / Power Manipulations / Rank 2 Power Manipulations / Lock of Fate (old line 1595)
- Feature: Shade Caller / Default / Twisted Soul (old line 1606)
- Feature: Shade Caller / Default / Living Shadow (old line 1612)
- Feature: Shade Caller / Default / World of Darkness (old line 1618)
- Feature: Shade Caller / Default / Dark Soul (old line 1636)
- Feature: Apparition / Default / Apparition (old line 1644)
- Feature: Apparition / Default / Too Spooky (old line 1656)
- Feature: Apparition / Default / Silent Assassin (old line 1662)
- Feature: Apparition / Default / Shadow Form (old line 1669)
- Feature: Apparition / Default / Phantom Menace (old line 1675)
- Edge: Basic Runes (old line 1826)
- Edge: Grace (old line 1830)
- Edge: Arcane Weapon Focus (old line 1835)
- Edge: Hawkeye (old line 1847)
- Edge: Saw That Coming (old line 1851)
- Edge: Opportunist (old line 1855)
- Edge: You Can Do Better (old line 1859)
- Edge: Scrap Efficiency (old line 1863)
- Edge: I Can Use This (old line 1867)
- Edge: Fast Hands (old line 1871)
- Edge: Up To Speed (old line 1875)
- Edge: Through The Pain (old line 1879)
- Feature: General / Default / Combat Medic (old line 1885)
- Feature: General / Default / Mixed Power (old line 1899)
- Feature: General / Default / Speed Demon (old line 1905)
- Feature: General / Default / Ow The Edge (old line 1915)
- Feature: General / Default / Natural Selection (old line 1927)
- Feature: General / Default / All-Seeing Eyes (old line 1933)

## Unmatched original blocks

These can be supporting material rather than standalone features; no automatic rename is assumed.

### Item: Rainbow Gem — Artificer (line 299)

> Prerequisites: Rainbow Light, Expert Occult Education
> Ingredients: Two Shards of each Color.
> Effect: You create a Rainbow Gem that may be crafted to be worn as your choice of an Accessory Item, Head Slot Item, or Hand or Off-Hand Item. This item has the same effect as a Focus, except that as a Standard Action, any Trainer with Expert Occult Education Rank or higher may change which Stat the Rainbow Amulet is attuned to.

## Current entries outside the original named blocks

The original is a partial revision document. The entries below have no matched named block in its feature/edge sections; this does not establish that they were added later. Nested structures may instead be represented by an original table.

### Features (585)

- General / Default / Command Versatility
- General / Default / Press
- General / Default / Quick Switch
- General / Default / Species Savant
- General / Default / Tutoring
- General / Default / Agility Training
- General / Default / Brutal Training
- General / Default / Focused Training
- General / Default / Inspired Training
- General / Default / Commander's Voice
- General / Default / Focused Command
- General / Default / Ravager Orders
- General / Default / Ravager Orders / Reckless Advance
- General / Default / Marksman Orders
- General / Default / Marksman Orders / Trick Shot
- General / Default / Marksman Orders / Long Shot
- General / Default / Trickster Orders
- General / Default / Trickster Orders / Capricious Whirl
- General / Default / Trickster Orders / Dazzling Dervish
- General / Default / Guardian Orders
- General / Default / Guardian Orders / Brace for Impact
- General / Default / Guardian Orders / Sentinel Stance
- General / Default / Precision Orders
- General / Default / Precision Orders / Pinpoint Strike
- General / Default / Precision Orders / Perfect Aim
- General / Default / Blur
- General / Default / Defender
- General / Default / Dive
- General / Default / Fighter's Versatility
- General / Default / Multi-Tasking
- General / Default / Signature Move
- General / Default / Type Expertise
- General / Default / First Aid Expertise
- General / Default / Let Me Help You With That
- General / Default / Poké Ball Crafter
- General / Default / PokéManiac
- General / Default / Psionic Sight
- General / Default / Skill Monkey
- General / Default / Arcane Training
- General / Default / Smith
- General / Default / Type Sync
- General / Default / Nurse
- Ace Trainer / Default / Ace Trainer
- Ace Trainer / Default / Perseverance
- Ace Trainer / Default / Elite Trainer
- Ace Trainer / Default / Critical Moment
- Ace Trainer / Default / Top Percentage
- Ace Trainer / Default / Signature Technique
- Ace Trainer / Default / Champ in the Making
- Capture Specialist / Default / Capture Specialist
- Capture Specialist / Default / Advanced Capture Techniques
- Capture Specialist / Default / Captured Momentum
- Capture Specialist / Default / Gotta Catch 'Em All
- Capture Specialist / Default / Capture Techniques / Capture Skills
- Capture Specialist / Default / Capture Techniques / Curve Ball
- Capture Specialist / Default / Capture Techniques / Devitalizing Throw
- Capture Specialist / Default / Capture Techniques / Fast Pitch
- Capture Specialist / Default / Capture Techniques / Snare
- Capture Specialist / Default / Capture Techniques / Tools of the Trade
- Capture Specialist / Default / Capture Techniques / Catch Combo
- Capture Specialist / Default / Capture Techniques / False Strike
- Capture Specialist / Default / Capture Techniques / Relentless Pursuit
- Coordinator / Default / Innovation Moves
- Hobbyist / Default / Hobbyist
- Hobbyist / Default / Dilettante
- Hobbyist / Default / Dabbler
- Hobbyist / Default / Look and Learn
- Mentor / Default / Mentor
- Mentor / Default / Lessons
- Mentor / Default / Expand Horizons
- Mentor / Default / Guidance
- Mentor / Default / Move Tutor
- Mentor / Default / Egg Tutor
- Mentor / Default / Lifelong Learning
- Mentor / Default / Mentor Lessons / Changing Viewpoints
- Mentor / Default / Mentor Lessons / Empowered Development
- Mentor / Default / Mentor Lessons / Corrective Learning
- Mentor / Default / Mentor Lessons / Versatile Teachings
- Duelist / Default / Duelist
- Duelist / Default / Expend Momentum
- Duelist / Default / Effective Methods
- Duelist / Default / Directed Focus
- Duelist / Default / Type Methodology
- Duelist / Default / Duelist's Manual
- Duelist / Default / Seize The Moment
- Taskmaster / Default / Taskmaster
- Taskmaster / Default / Quick Healing
- Taskmaster / Default / Savage Strike
- Taskmaster / Default / Strike of the Whip
- Taskmaster / Default / Pain Resistance
- Taskmaster / Default / Press On!
- Taskmaster / Default / Desperate Strike
- Taskmaster / Default / Deadly Gambit
- Trickster / Default / Trickster
- Trickster / Default / Bag of Tricks
- Trickster / Default / Stacked Deck
- Trickster / Default / Flourish
- Trickster / Default / Encore Performance
- Trickster / Default / Sleight
- Trickster / Default / Trickster Techniques / Mind Games
- Trickster / Default / Trickster Techniques / Escape Artist
- Trickster / Default / Trickster Techniques / Shell Game
- Trickster / Default / Trickster Techniques / Impromptu Trick
- Stat Ace / Attack / Stat Ace
- Stat Ace / Defense / Stat Ace
- Stat Ace / Special Attack / Stat Ace
- Stat Ace / Special Defense / Stat Ace
- Stat Ace / Speed / Stat Ace
- Stat Ace / Attack / Stat Link
- Stat Ace / Defense / Stat Link
- Stat Ace / Special Attack / Stat Link
- Stat Ace / Special Defense / Stat Link
- Stat Ace / Speed / Stat Link
- Stat Ace / Attack / Stat Training
- Stat Ace / Defense / Stat Training
- Stat Ace / Special Attack / Stat Training
- Stat Ace / Special Defense / Stat Training
- Stat Ace / Speed / Stat Training
- Stat Ace / Attack / Stat Maneuver
- Stat Ace / Defense / Stat Maneuver
- Stat Ace / Special Attack / Stat Maneuver
- Stat Ace / Special Defense / Stat Maneuver
- Stat Ace / Speed / Stat Maneuver
- Stat Ace / Attack / Stat Mastery
- Stat Ace / Defense / Stat Mastery
- Stat Ace / Special Attack / Stat Mastery
- Stat Ace / Special Defense / Stat Mastery
- Stat Ace / Speed / Stat Mastery
- Stat Ace / Attack / Stat Embodiment
- Stat Ace / Defense / Stat Embodiment
- Stat Ace / Special Attack / Stat Embodiment
- Stat Ace / Special Defense / Stat Embodiment
- Stat Ace / Speed / Stat Embodiment
- Stat Ace / Attack / Stat Stratagem
- Stat Ace / Defense / Stat Stratagem
- Stat Ace / Special Attack / Stat Stratagem
- Stat Ace / Special Defense / Stat Stratagem
- Stat Ace / Speed / Stat Stratagem
- Type Ace / Bug / Type Ace
- Type Ace / Dark / Type Ace
- Type Ace / Dragon / Type Ace
- Type Ace / Electric / Type Ace
- Type Ace / Fairy / Type Ace
- Type Ace / Fighting / Type Ace
- Type Ace / Fire / Type Ace
- Type Ace / Flying / Type Ace
- Type Ace / Ghost / Type Ace
- Type Ace / Grass / Type Ace
- Type Ace / Ground / Type Ace
- Type Ace / Ice / Type Ace
- Type Ace / Normal / Type Ace
- Type Ace / Poison / Type Ace
- Type Ace / Psychic / Type Ace
- Type Ace / Rock / Type Ace
- Type Ace / Steel / Type Ace
- Type Ace / Water / Type Ace
- Type Ace / Bug / Type Refresh
- Type Ace / Dark / Type Refresh
- Type Ace / Dragon / Type Refresh
- Type Ace / Electric / Type Refresh
- Type Ace / Fairy / Type Refresh
- Type Ace / Fighting / Type Refresh
- Type Ace / Fire / Type Refresh
- Type Ace / Flying / Type Refresh
- Type Ace / Ghost / Type Refresh
- Type Ace / Grass / Type Refresh
- Type Ace / Ground / Type Refresh
- Type Ace / Ice / Type Refresh
- Type Ace / Normal / Type Refresh
- Type Ace / Poison / Type Refresh
- Type Ace / Psychic / Type Refresh
- Type Ace / Rock / Type Refresh
- Type Ace / Steel / Type Refresh
- Type Ace / Water / Type Refresh
- Type Ace / Bug / Move Sync
- Type Ace / Dark / Move Sync
- Type Ace / Dragon / Move Sync
- Type Ace / Electric / Move Sync
- Type Ace / Fairy / Move Sync
- Type Ace / Fighting / Move Sync
- Type Ace / Fire / Move Sync
- Type Ace / Flying / Move Sync
- Type Ace / Ghost / Move Sync
- Type Ace / Grass / Move Sync
- Type Ace / Ground / Move Sync
- Type Ace / Ice / Move Sync
- Type Ace / Normal / Move Sync
- Type Ace / Poison / Move Sync
- Type Ace / Psychic / Move Sync
- Type Ace / Rock / Move Sync
- Type Ace / Steel / Move Sync
- Type Ace / Water / Move Sync
- Type Ace / Bug / Insectoid Utility
- Type Ace / Bug / Iterative Evolution
- Type Ace / Bug / Chitin Shield
- Type Ace / Bug / Disruption Order
- Type Ace / Dark / Clever Ruse
- Type Ace / Dark / Sneak Attack
- Type Ace / Dark / Devious
- Type Ace / Dark / Black-Out Strike
- Type Ace / Electric / Lockdown
- Type Ace / Electric / Overload
- Type Ace / Electric / Shocking Speed
- Type Ace / Electric / Chain Lightning
- Type Ace / Fire / Brightest Flame
- Type Ace / Fire / Trail Blazer
- Type Ace / Fire / Incandescence
- Type Ace / Fire / Fan The Flames
- Type Ace / Flying / Celerity
- Type Ace / Flying / Gale Strike
- Type Ace / Flying / Zephyr Shield
- Type Ace / Flying / Tornado Charge
- Type Ace / Ghost / Ghost Step
- Type Ace / Ghost / Haunting Curse
- Type Ace / Ghost / Vampirism
- Type Ace / Ghost / Boo!
- Type Ace / Grass / Foiling Foliage
- Type Ace / Grass / Sunlight Within
- Type Ace / Grass / Enduring Bloom
- Type Ace / Grass / Cross-Pollinate
- Type Ace / Ground / Mold the Earth
- Type Ace / Ground / Desert Heart
- Type Ace / Ground / Earthroil
- Type Ace / Ground / Upheaval
- Type Ace / Ice / Glacial Ice
- Type Ace / Ice / Polar Vortex
- Type Ace / Ice / Arctic Zeal
- Type Ace / Ice / Deep Cold
- Type Ace / Normal / Extra Ordinary
- Type Ace / Normal / Plainly Perfect
- Type Ace / Normal / New Normal
- Type Ace / Normal / Simple Improvements
- Type Ace / Poison / Potent Venom
- Type Ace / Poison / Debilitate
- Type Ace / Poison / Miasma
- Type Ace / Poison / Corrosive Blight
- Type Ace / Rock / Gravel Before Me
- Type Ace / Rock / Bigger and Boulder
- Type Ace / Rock / Tough as Schist
- Type Ace / Rock / Gneiss Aim
- Type Ace / Steel / Polished Shine
- Type Ace / Steel / Iron Grit
- Type Ace / Steel / Assault Armor
- Type Ace / Steel / True Steel
- Type Ace / Water / Flood!
- Type Ace / Water / Fishbowl Technique
- Type Ace / Water / Fountain of Life
- Type Ace / Water / Aqua Vortex
- Chef / Default / Chef
- Chef / Default / Hits the Spot
- Chef / Default / Culinary Appreciation
- Chef / Default / Accentuated Taste
- Chef / Default / Complex Aftertaste
- Chef / Default / Dietician
- Chef / Default / Dumplings
- Chef / Default / Chef Recipes / Tasty Snacks
- Chef / Default / Chef Recipes / Tasty Snacks / Salty Surprise
- Chef / Default / Chef Recipes / Tasty Snacks / Spicy Wrap
- Chef / Default / Chef Recipes / Tasty Snacks / Sour Candy
- Chef / Default / Chef Recipes / Tasty Snacks / Dry Wafer
- Chef / Default / Chef Recipes / Tasty Snacks / Bitter Treat
- Chef / Default / Chef Recipes / Tasty Snacks / Sweet Confection
- Chef / Default / Chef Recipes / Meal Planner
- Chef / Default / Chef Recipes / Hearty Meal
- Chef / Default / Chef Recipes / Bait Mixer
- Chef / Default / Chef Recipes / Preserves
- Chef / Default / Chef Recipes / Leftovers
- Chef / Default / Chef Recipes / Vitamins
- Researcher / Core / Researcher
- Researcher / General / Breadth of Knowledge
- Researcher / General / Bookworm
- Researcher / General / Well Read
- Researcher / General / Echoes of the Future
- Researcher / Apothecary / Apothecary
- Researcher / Apothecary / Patch Cure
- Researcher / Apothecary / Affliction Techniques
- Researcher / Apothecary / Medicinal Blend
- Researcher / Apothecary / Apothecary Recipes / Restorative Science
- Researcher / Apothecary / Apothecary Recipes / Super Cures
- Researcher / Apothecary / Apothecary Recipes / Hyper Cures
- Researcher / Apothecary / Apothecary Recipes / Performance Enhancers
- Researcher / Artificer / Artificer Recipes / Type Booster
- Researcher / Artificer / Artificer Recipes / Type Brace
- Researcher / Artificer / Artificer Recipes / Focus Gem
- Researcher / Artificer / Artificer Recipes / Chakra Crystal
- Researcher / Artificer / Artificer Recipes / Rainbow Gem
- Researcher / Artificer / Artificer Recipes / Plate Crafter
- Researcher / Botany / Seed Bag
- Researcher / Botany / Top Tier Berries
- Researcher / Botany / Herb Lore
- Researcher / Chemistry / Chemist
- Researcher / Chemistry / Chemical Warfare
- Researcher / Chemistry / Caustic Chemistry
- Researcher / Chemistry / Playing God
- Researcher / Chemistry / Chemistry Recipes / Enhancers
- Researcher / Chemistry / Chemistry Recipes / Pester Balls: Disorient
- Researcher / Chemistry / Chemistry Recipes / Pester Balls: Pain
- Researcher / Chemistry / Chemistry Recipes / Pester Balls: Shut Down
- Researcher / Climatology / Climatology
- Researcher / Climatology / Climate Control
- Researcher / Climatology / Weather Systems
- Researcher / Climatology / Extreme Weather
- Researcher / Gadgeteer / Improvised Gadgets
- Researcher / Gadgeteer / I Meant to Do That
- Researcher / Gadgeteer / Capsule Science
- Researcher / Gadgeteer / Enhanced Capsules
- Researcher / Engineer / Engineer
- Researcher / Engineer / Robofighter
- Researcher / Engineer / Overclock
- Researcher / Engineer / Experimental AI
- Researcher / Engineer / Engineer Recipes / Robotics 101
- Researcher / Engineer / Engineer Recipes / Firmware Update
- Researcher / Engineer / Engineer Recipes / Kitbash King
- Researcher / Engineer / Engineer Recipes / Futuretech
- Researcher / Jailbreaker / Jailbreaker
- Researcher / Jailbreaker / Poké Ball Mods
- Researcher / Jailbreaker / Fusion Cases
- Researcher / Jailbreaker / Case Specialist
- Researcher / Jailbreaker / Jailbreaker Recipes / Basic Cases
- Researcher / Jailbreaker / Jailbreaker Recipes / Trick Cases
- Researcher / Jailbreaker / Jailbreaker Recipes / Advanced Cases
- Researcher / Upgrader / Upgrader
- Researcher / Upgrader / Emergency Reactivation
- Researcher / Upgrader / Efficient Installation
- Researcher / Upgrader / Experimental Designs
- Researcher / Upgrader / Upgrader Recipes / Datajack
- Researcher / Upgrader / Upgrader Recipes / Eye Augments
- Researcher / Upgrader / Upgrader Recipes / Limb Augments
- Researcher / Upgrader / Upgrader Recipes / Body Augments
- Researcher / Upgrader / Upgrader Recipes / Dermal Augments
- Dancer / Default / Dancer
- Dancer / Default / Dancer / Dance Move
- Dancer / Default / Dance Form
- Dancer / Default / Beguiling Dance
- Dancer / Default / Dance Practice
- Dancer / Default / Choreographer
- Dancer / Default / Power Pirouette
- Dancer / Default / Passing Waltz
- Hunter / Default / Hunter
- Hunter / Default / Pack Tactics
- Hunter / Default / Surprise!
- Hunter / Default / Hunter's Reflexes
- Hunter / Default / Finisher
- Hunter / Default / Don't Look Away
- Hunter / Default / Pack Master
- Martial Artist / Guts / Martial Artist
- Martial Artist / Inner Focus / Martial Artist
- Martial Artist / Iron Fist / Martial Artist
- Martial Artist / Limber / Martial Artist
- Martial Artist / Reckless / Martial Artist
- Martial Artist / Technician / Martial Artist
- Martial Artist / Guts / Martial Training
- Martial Artist / Inner Focus / Martial Training
- Martial Artist / Iron Fist / Martial Training
- Martial Artist / Limber / Martial Training
- Martial Artist / Reckless / Martial Training
- Martial Artist / Technician / Martial Training
- Martial Artist / Guts / My Kung-Fu is Stronger
- Martial Artist / Inner Focus / My Kung-Fu is Stronger
- Martial Artist / Iron Fist / My Kung-Fu is Stronger
- Martial Artist / Limber / My Kung-Fu is Stronger
- Martial Artist / Reckless / My Kung-Fu is Stronger
- Martial Artist / Technician / My Kung-Fu is Stronger
- Martial Artist / Guts / Martial Achievement
- Martial Artist / Inner Focus / Martial Achievement
- Martial Artist / Iron Fist / Martial Achievement
- Martial Artist / Limber / Martial Achievement
- Martial Artist / Reckless / Martial Achievement
- Martial Artist / Technician / Martial Achievement
- Martial Artist / Guts / Martial Achievement / Wrestlemania
- Martial Artist / Guts / Second Strike
- Martial Artist / Inner Focus / Second Strike
- Martial Artist / Iron Fist / Second Strike
- Martial Artist / Limber / Second Strike
- Martial Artist / Reckless / Second Strike
- Martial Artist / Technician / Second Strike
- Martial Artist / Inner Focus / Martial Achievement / Heightened Intensity
- Martial Artist / Iron Fist / Martial Achievement / Pummeling Momentum
- Martial Artist / Limber / Martial Achievement / Bend Like the Willow
- Martial Artist / Reckless / Martial Achievement / Soft Landing
- Martial Artist / Technician / Martial Achievement / Whirlwind Strikes
- Musician / Default / Musician
- Musician / Default / Musician / Song of Courage
- Musician / Default / Musician / Song of Might
- Musician / Default / Musician / Song of Life
- Musician / Default / Musical Ability
- Musician / Default / Mt. Moon Blues
- Musician / Default / Cacophony
- Musician / Default / Noise Complaint
- Musician / Default / Voice Lessons
- Musician / Default / Power Chord
- Provocateur / Default / Provocateur
- Provocateur / Default / Push Buttons
- Provocateur / Default / Quick Wit
- Provocateur / Default / Mixed Messages
- Provocateur / Default / Powerful Motivator
- Provocateur / Default / Play Them Like a Fiddle
- Provocateur / Default / Enchanting Gaze
- Rogue / Default / Rogue
- Rogue / Default / Cutthroat
- Rogue / Default / Dirty Fighting
- Rogue / Default / Unexpected Attacks
- Rogue / Default / Underhanded Tactics
- Rogue / Default / Street Fighter
- Rogue / Default / Scoundrel's Strike
- Tumbler / Default / Tumbler
- Tumbler / Default / Aerialist
- Tumbler / Default / Quick Gymnastics
- Tumbler / Default / Flip Out
- Tumbler / Default / Death From Above
- Tumbler / Default / Quick Reflexes
- Tumbler / Default / Burst of Speed
- Aura Guardian / Default / Aura Guardian
- Aura Guardian / Default / Aura Reader
- Aura Guardian / Default / The Power of Aura
- Aura Guardian / Default / Sword of Body and Soul
- Aura Guardian / Default / Ambient Aura
- Aura Guardian / Default / Aura Mastery
- Channeler / Default / Channeler
- Channeler / Default / Shared Senses
- Channeler / Default / Battle Synchronization
- Channeler / Default / Spirit Boost
- Channeler / Default / Power Conduit
- Channeler / Default / Pain Dampening
- Channeler / Default / Soothing Connection
- Hex Maniac / Default / Hex Maniac
- Hex Maniac / Default / Hex Maniac Studies
- Hex Maniac / Default / Diffuse Pain
- Hex Maniac / Default / Malediction
- Hex Maniac / Default / Grand Hex
- Telekinetic / Default / Telekinetic
- Telekinetic / Default / PK Alpha
- Telekinetic / Default / PK Omega
- Telekinetic / Default / Power of the Mind
- Telekinetic / Default / PK Combat
- Telekinetic / Default / Telekinetic Burst
- Telekinetic / Default / Psionic Overload
- Telepath / Default / Telepath
- Telepath / Default / Honed Mind
- Telepath / Default / Telepathic Awareness
- Telepath / Default / Thought Detection
- Telepath / Default / Telepathic Warning
- Telepath / Default / Mental Assault
- Telepath / Default / Suggestion
- Warper / Default / Warper
- Warper / Default / Space Distortion
- Warper / Default / Warping Ground
- Warper / Default / Strange Energy
- Warper / Default / Farcast
- Warper / Default / Warped Transmission
- Warper / Default / Reality Bender
- Backpacker / Default / Backpacker
- Backpacker / Default / Item Mastery
- Backpacker / Default / Equipment Savant
- Backpacker / Default / Hero's Journey
- Backpacker / Default / Backpacker Talents / Call to Adventure
- Backpacker / Default / Backpacker Talents / Frisk
- Backpacker / Default / Backpacker Talents / Handyman
- Backpacker / Default / Backpacker Talents / Hat Trick
- Backpacker / Default / Backpacker Talents / Movement Mastery
- Backpacker / Default / Backpacker Talents / Sole Power
- Backpacker / Default / Backpacker Talents / Wayfarer
- Backpacker / Default / Backpacker Talents / Wear it Better
- Medic / Default / Medic
- Medic / Default / Front Line Healer
- Medic / Default / Medical Techniques
- Medic / Default / I'm a Doctor
- Medic / Default / Proper Care
- Medic / Default / Stay With Us!
- Berserker / Default / Berserker
- Berserker / Default / Power of Rage
- Berserker / Default / Lessons In Rage and Pain
- Berserker / Default / Frenzy
- Berserker / Default / Fight On and On
- Berserker / Default / Crash and Smash
- Berserker / Default / Push it to the Limit
- Fortress / Default / Fortress
- Fortress / Default / Slow or Steady
- Fortress / Default / Stalwart Bastion
- Fortress / Default / Shield Bearer
- Fortress / Default / Wall of Iron
- Fortress / Default / Guardian's Punishment
- Fortress / Default / Unstoppable Will
- Skirmisher / Default / Skirmisher
- Skirmisher / Default / Nimble Steps
- Skirmisher / Default / Counter Stance
- Skirmisher / Default / Harrier
- Skirmisher / Default / Weapon Finesse
- Skirmisher / Default / Outmaneuver
- Skirmisher / Default / Swift Strikes
- Swarmlord / Arachnid / Arachnid's Embrace
- Swarmlord / Arachnid / How To Shoot Web
- Swarmlord / Monarch / How To Shoot Web
- Swarmlord / Arachnid / Broodlord
- Swarmlord / Monarch / Broodlord
- Swarmlord / Arachnid / Pheromone Markers
- Swarmlord / Monarch / Pheromone Markers
- Swarmlord / Arachnid / Enhanced Embrace
- Swarmlord / Monarch / Enhanced Embrace
- Swarmlord / Monarch / Monarch's Embrace
- Herald of Pride / Default / Herald of Pride
- Herald of Pride / Default / Noblesse Oblige
- Herald of Pride / Default / Channel the Dragon's Spirit
- Herald of Pride / Default / Bare the Dragon's Claws
- Herald of Pride / Default / Call the Dragon's Rage
- Herald of Pride / Default / Rouse the Dragon's Blood
- Herald of Pride / Default / Sovereignty
- Spark Master / Default / Spark Master
- Spark Master / Default / Magnetize
- Spark Master / Default / Body of Lightning
- Spark Master / Default / Bottled Lightning
- Spark Master / Default / Storm Wizard
- Glamour Weaver / Default / Glamour Weaver
- Glamour Weaver / Default / Fey Law
- Glamour Weaver / Default / Passionato Harmony
- Glamour Weaver / Default / Lucky Clover Grand Finale
- Glamour Weaver / Default / Glamour Mastery
- Glamour Weaver / Default / Enchanting Transformation
- Glamour Weaver / Default / Magical Burst
- Fire Bringer / Default / Fire Bringer
- Fire Bringer / Default / Fiery Soul
- Fire Bringer / Default / Firebrand
- Fire Bringer / Default / Burning Passion
- Fire Bringer / Default / Blazing Inferno
- Fire Bringer / Default / Fire Breather
- Wind Runner / Default / Wind Runner
- Wind Runner / Default / One With the Winds
- Wind Runner / Default / Flight
- Wind Runner / Default / Gale Speed
- Wind Runner / Default / Raging Winds
- Druid / Flower / Flower Oath
- Druid / Flower / Green Path
- Druid / Fungal / Green Path
- Druid / Wood / Green Path
- Druid / Flower / Overgrowth
- Druid / Fungal / Overgrowth
- Druid / Wood / Overgrowth
- Druid / Flower / Druid's Call
- Druid / Fungal / Druid's Call
- Druid / Wood / Druid's Call
- Druid / Flower / Nature's Embrace
- Druid / Fungal / Nature's Embrace
- Druid / Wood / Nature's Embrace
- Druid / Fungal / Fungal Oath
- Druid / Wood / Wood Oath
- Frost Touched / Default / Frost Touched
- Frost Touched / Default / The Cold Never Bothered Me Anyway
- Frost Touched / Default / Glacial Defense
- Frost Touched / Default / Frozen Domain
- Frost Touched / Default / Winter is Coming
- Frost Touched / Default / Winter's Herald
- Prism / Default / Prism
- Prism / Default / Blinding Brightness
- Prism / Default / Sparkle
- Prism / Default / Rainbow Surge
- Prism / Default / Lucent Mirage
- Prism / Default / Luminous Aura
- Prism / Default / Prismatic Alignment
- Miasmic / Default / Miasmic
- Miasmic / Default / Flexible Form
- Miasmic / Default / Vile Body
- Miasmic / Default / Miasma's Call
- Miasmic / Default / Miasma Unleashed
- Miasmic / Default / Miasmic Spray
- Steelheart / Default / Steelheart
- Steelheart / Default / Champion of Steel
- Steelheart / Default / Steel Wind
- Steelheart / Default / Reactive Armour
- Steelheart / Default / Impenetrable
- Steelheart / Default / Master of Arms
- Steelheart / Default / Master of Arms / Call to Arms
- Steelheart / Default / Master of Arms / Unlimited Steel Works
- Steelheart / Default / Man of Steel
- Maelstrom / Default / Maelstrom
- Maelstrom / Default / Water's Shroud
- Maelstrom / Default / Hydro Jet
- Maelstrom / Default / Oceanic Feeling
- Maelstrom / Default / Call The Current
- Glitch Bender / Default / Glitch Bender
- Glitch Bender / Default / I Am Error
- Glitch Bender / Default / Null Error
- Glitch Bender / Default / Corrupt Reality
- Glitch Bender / Default / Code Injection
- Glitch Bender / Default / Glitch Shuffle
- Glitch Bender / Default / Glitch Burst

### Edges (70)

- Acrobat
- Adept Skills
- Apricorn Balls
- Art of Stealth
- Athletic Initiative
- Bad Mood
- Basic Balls
- Basic Cooking
- Basic Martial Arts
- Basic Psionics
- Basic Skills
- Beast Master
- Breeder
- Categoric Inclination
- Charmer
- Confidence Artist
- Defensive Hacking
- Demoralize
- Dream Architect
- Dynamism
- Elemental Connection
- Emergency Repairs
- Expert Manipulator
- Expert Skills
- Expert Trickster
- Field Clinic
- Flustering Charisma
- Gem Lore
- Glitched Existence
- Gravity Training
- Green Thumb
- Groomer
- Instinctive Aptitude
- Instruction
- Intimidating Presence
- Iron Mind
- Kip Up
- Leader
- Master Skills
- Medic Training
- Mounted Prowess
- Mystic Senses
- Nimble Movement
- Paleontologist
- Poké Ball Repair
- Pokébot Training
- PokéPsychologist
- Power Boost
- Psychic Navigator
- Quick Case
- Repel Crafter
- Scholar
- Shock Resistance
- Skill Enhancement
- Skill Stunt
- Slippery
- Smooth
- Sneak's Tricks
- Stamina
- Survival Drive
- Swimmer
- Tag Scribe
- Throwing Masteries
- Train the Reserves
- Trainer of Champions
- Traveler
- Virtuoso
- Wallrunner
- Weapon of Choice
- Work Up
