# Guide d'écriture d'une vidéo Cotidie

Lire aussi `DA.md` (charte visuelle, validée par le propriétaire du compte — ne pas la modifier).
Exemple complet : `videos/001_milon_revolt.json`.

## Fond
- Niche : la motivation par l'exemple de **personnalités** réelles. **Une vidéo sur deux** : une personnalité moderne (sportifs, entrepreneurs, militaires, scientifiques, chefs d'État : Goggins, Ali, Kobe, Edison, Mandela…), puis une figure antique (Marc Aurèle, Sénèque, Épictète, Spartiates, Romains). L'ordre est fixé par `IDEAS.md`. Histoires **vraies** et vérifiables.
- **Les images doivent montrer le sujet.** `scripts/today.py` donne `subject_tags` et `subject_images` : les images du sujet du jour (photos de la personnalité, ou gravures de l'événement antique).
  - **Personnalité moderne : TOUTES les images (scènes, plans rapides, couverture) sont des photos de cette personne, et rien d'autre.** `today.py` ne propose que ses photos et le montage remplace automatiquement toute autre image.
  - Sujet antique : accroche, couverture et au moins la moitié des scènes avec une image de `subject_images`.
  - Pour une personnalité moderne : `"tags": [les subject_tags]` sur **chaque** scène, pour que les plans rapides restent sur la personne. Jamais de statue grecque pour illustrer une personnalité moderne.
  - Si `subject_images` est vide : choisir les images de la sélection les plus proches du sujet, et l'écrire dans la notification (« images manquantes pour … ») pour que le propriétaire demande l'ajout.
- **Crédits photo** : si `credits` (sortie de `today.py`) n'est pas vide pour les images utilisées, ajouter à la fin de la description une ligne « 📷 » avec les auteurs et licences, ex. « 📷 Wikimedia Commons : J. Smith (CC BY-SA 4.0) ». C'est obligatoire pour les licences CC BY et CC BY-SA.
- Exactitude : pas de fausse citation ni de chiffre inventé. En cas de doute, formuler « la légende raconte… ».
- **Vouvoiement**. Phrases courtes, rythmées, qui se terminent par un appel à l'action concret.
- Structure : accroche choc en 1 phrase (≤ 3 s) → histoire → leçon → application concrète « aujourd'hui… » → chute forte.
- Longueur : **55 à 70 mots, 20 à 25 s**. Bilan du 29/11 : sur les vidéos 002-008, il ne reste qu'un tiers des spectateurs à 5 s et ils regardent 5 à 8 s en moyenne. Plus court = plus de vidéos vues jusqu'au bout. Pas d'introduction, pas de contexte avant le fait choc.
- **Les 3 premières secondes décident de tout** :
  - 1re scène = **le visage du sujet** en gros plan (photo de la personnalité, ou buste/statue pour l'Antiquité), jamais un décor ni une silhouette ;
  - **personnalité moderne : son NOM écrit dans le `hook` dès la 1re image** (« *MUHAMMAD ALI* DÉTESTAIT S'ENTRAÎNER », « *EDISON* A TOUT PERDU À 67 ANS »). Un visage connu + son nom = reconnaissance immédiate. Jamais de périphrase (« le plus grand boxeur… ») ;
  - 1re phrase lue = le fait choc lui-même, ≤ 8 mots, avec le nom (« Muhammad Ali détestait s'entraîner. ») ;
  - **2e phrase (avant 5 s) = la promesse** de ce que le spectateur va gagner à rester (« Mais une phrase l'a fait tenir 20 ans. »), avec `hit: true` ;
  - champ `hook` : 4 à 8 mots en MAJUSCULES affichés en haut dès la 1re image (1 mot-clé entre *étoiles*, le nom pour une personnalité). Par défaut = `cover_title`.
- **Relance à mi-vidéo** (vers 10-12 s) : une phrase de rupture qui relance l'attention (« Mais le plus fou, c'est… », « Et c'est là que tout bascule. »), avec `hit: true` et un fond `blue`.
- Public (statistiques TikTok) : surtout 25-34 ans puis 18-24 ans, France/Belgique/Suisse. Ancrer la leçon dans leur quotidien : travail, procrastination, salle de sport après le boulot, réveil, téléphone, argent, constance.
- **Contenu « utile » = boost TikTok.** La 001 (Milon) a reçu +284 vues gratuites parce que « les spectateurs l'ont trouvée très utile ». Chaque vidéo doit donc laisser **une action précise, faisable aujourd'hui, en moins de 5 minutes**, formulée comme une consigne (« Ce soir, notez 3 victoires passées. », « Demain, réglez le réveil 15 min plus tôt et levez-vous au 1er son. »). Pas une morale vague (« Soyez discipliné »). Placer cette consigne juste avant la chute, avec `tag` (ex. « À FAIRE ») ou `big`. L'histoire reste le cœur de la vidéo ; la consigne en est la conséquence directe.
- Fin : terminer sur une phrase qui donne envie de revoir le début (boucle) ; l'écran de fin ne dure qu'1 s.

## Format « citation » (8 à 10 s, sans voix) — `"format": "citation"`
Rendu par `pipe/quote.py` : visage du sujet, son nom en haut dès la 1re image, une phrase qui tombe mot par mot sur la musique (intégrée), puis 1 à 2 autres photos.
```json
{"format": "citation", "name": "Muhammad Ali", "label": "Boxeur · 1942-2016",
 "quote": "Ne lâche pas. Souffre maintenant, et vis le reste de ta vie en *champion*.",
 "imgs": ["p_ali_0", "p_ali_b2", "p_ali_2"], "duration": 9,
 "title": "…", "description": "…", "hashtags": ["…"], "cover_title": "…", "cover_label": "…", "cover_img": "p_ali_0", "pool": ["…"]}
```
- `quote` : 6 à 16 mots, 1 mot-clé entre *étoiles*. **Une vraie citation, bien attestée** (traduction française fidèle) ; à défaut, **pas de guillemets** : une phrase factuelle choc sur la personne (« Recalé au lycée. Six titres NBA. »). Jamais de citation inventée ou douteuse.
- `name` : le nom tel qu'on le connaît ; `label` : domaine · dates (« Boxeur · 1942-2016 »).
- `imgs` : 2 à 3 images de `subject_images` (personnalité moderne : uniquement ses photos), la plus forte (visage de face) en premier.
- `duration` : 8 à 10 (9 par défaut).
- Description et hashtags : mêmes règles que le format narré.

## Format narré — JSON
Pas de champ `"music"` : le montage intègre automatiquement la musique hard tek générée (aucun son à ajouter dans TikTok, aucun droit d'auteur).

```json
{
 "title": "...", "brand": "COTIDIE",
 "title": "Titre court et accrocheur",
 "description": "voir « Style de la description » ci-dessous",
 "hashtags": ["5 à 7 : voir « Hashtags » ci-dessous"],
 "hook": "4 à 8 mots en MAJUSCULES affichés dès la 1re image, 1 mot-clé entre *étoiles*",
 "cover_title": "4 à 7 mots en MAJUSCULES, 1 mot-clé entre *étoiles* (bleu glacé)",
 "cover_label": "petite ligne en haut (date, époque, nom)",
 "cover_img": "clé de l'image la plus forte de la banque pour la couverture",
 "pool": ["... recopier la liste pool de scripts/today.py ..."],
 "scenes": [ { "t": "texte lu", ... }, ... ]
}
```
Champs d'une scène (une scène = un bout de phrase, 10 à 16 scènes par vidéo) :
- `t` (obligatoire) : texte lu. `*mots*` = mot-clé bleu glacé, `^mots^` = mot fort en bloc blanc (1 à 2 marquages par scène max).
- `join: true` : la scène continue la même phrase que la précédente (pas de coupure dans la voix).
- `img` : image principale (clé de la banque ci-dessous). `tags` : thèmes pour les plans rapides suivants (sinon ceux de l'image).
- `bg` : `dark` (défaut), `light` (marbre clair), `blue` (moments forts). Pas plus d'1 scène sur 3 en `light`/`blue`.
- `hit: true` : flash + secousse + impact (accroche, révélation, chute). 3 à 5 par vidéo.
- `drop: true` : sur la 2e ou 3e scène (fin de l'accroche).
- `label` : petit titre en haut (date, nom). `tag` : bande blanche « scotch » (2-3 mots MAJUSCULES). `big` : gros texte plein écran (chiffre, mot latin). `counter: [a, b]` : compteur animé. `hold: true` : pas de plans rapides (silhouette, compteur).
- `size` : taille de l'image (0.6-1.2). `fx: "blur"` : entrée floue.
- `pause` : inutile en général (les phrases s'enchaînent naturellement).
- Ne pas mettre `voice`, `rate`, `bpm` : les réglages par défaut sont ceux validés.

## Style de la description (validé par le propriétaire)
Exactement 3 temps, 2 à 3 phrases au total, 25 à 40 mots :
1. **Accroche** : un fait précis et intrigant **avec le nom du personnage en clair** (nom + chiffre/époque + promesse), ex. « Muhammad Ali détestait chaque minute de son entraînement. » ou « Il y a 2500 ans, un lutteur grec a découvert le seul secret de la force qui marche encore aujourd'hui. »
2. **Chute courte** avec points de suspension, qui révèle le secret sans tout dire, ex. « Juste un veau… et de la constance. »
3. **Un emoji** (🏛️ pour l'Antiquité ; 🥊 🏀 ⚡ 🔥 etc. adapté au sujet pour une personnalité moderne) puis **une question courte au vouvoiement** qui pousse à commenter, ex. « Vous ajoutez quoi aujourd'hui ? »
   La question renvoie de préférence à l'action donnée dans la vidéo (« Vous commencez ce soir ? », « Quelle est votre 1re victoire ? »).

Modèle de référence (vidéo 001) :
> Il y a 2500 ans, un lutteur grec a découvert le seul secret de la force qui marche encore aujourd'hui. Juste un veau… et de la constance. 🏛️ Vous ajoutez quoi aujourd'hui ?

## Hashtags (5 à 7, propres au sujet)
TikTok classe les vidéos d'après leurs mots-clés : les hashtags doivent dire **de qui et de quoi** parle la vidéo.
- 2 à 3 sur le sujet : le nom (#muhammadali, #edison, #seneque, #sparte) et son domaine (#boxe, #basket, #inventeur, #histoire, #rome).
- 2 sur le thème de la leçon : #discipline, #motivation, #mental, #reussite, #persévérance.
- 1 à 2 larges : #developpementpersonnel, #mindset.
- `#stoicisme` **uniquement** pour un philosophe stoïcien (Marc Aurèle, Sénèque, Épictète). `#musculation` uniquement si la vidéo parle d'entraînement physique.
- Jamais deux vidéos de suite avec la même liste.

Pas de listes, pas de « Pas d'appli. Pas de coach. » en rafale, pas plus d'un emoji (hors ligne 📷 des crédits), pas de hashtags dans la description (ils vont dans `hashtags`).

## Nudité : interdite
La vidéo 001 (Milon) a été **supprimée par la modération automatique de TikTok** le 23/11/2026 : sa couverture et sa 1re image montraient des lutteurs nus. Les images à nudité intégrale sont listées dans `library_exclus.json` et retirées de la rotation. Ne jamais les choisir en `img` ni en `cover_img`. Préférer les bustes, têtes, armures, armes, ruines, animaux, statues drapées ou coupées à la taille.

## Banque d'images (121 images) et sélection du jour
`python3 scripts/today.py` donne la **sélection du jour** (`pool`, ~45 images, différente chaque jour) et son classement par thème (`by_tag`).
**Choisir les `img` uniquement dans `pool`** et recopier la liste `pool` telle quelle dans le JSON (champ `"pool"`) : les plans rapides seront tirés de cette sélection, ce qui évite de revoir les mêmes statues d'une vidéo à l'autre.

Banque complète (pour information) :
- `anger` : marcus_7, roman_2
- `armor` : aic_armr_1, aic_armr_3, aic_armr_4, aic_armr_5, aic_armr_8, aic_armr_9, aic_helm_1, aic_helm_3, aic_helm_5, aic_helm_6, aic_helm_7, aic_helm_9, aic_shield_2, aic_shield_6, aic_warr_2, armor_0, armor_7, helmet_0, helmet_3, helmet_6
- `athlete` : aic_athl_4, aic_spart_0, athlete_1, diad_2, protes_0
- `battle` : aic_atlas_2, aic_battle_0, aic_battle_4, aic_battle_6, aic_death_1, aic_gladi_4, aic_herc_5, aic_horse_4, aic_ruins_5, battle_4, battle_6, sarc_6
- `beast` : aic_death_4, aic_herc_0, aic_horse_1, aic_horse_3, aic_horse_8, aic_horse_9, aic_lion_1, aic_lion_2, bull_1, bull_4, greek_0, labors_3, labors_6, lionfight_1
- `bull` : aic_death_4, bull_1, bull_4, labors_6
- `death` : aic_battle_0, aic_death_1, aic_ruins_8, aic_skull_0, hourglass_3, skull_1, skull_5
- `doubt` : aic_bronzefig_5, aic_colos_1, aic_philo_6, aic_ruins_2, aic_ruins_6, aic_sea_0, aic_warr_8, bronze_2, melen_0, titan_0
- `eagle` : aic_eagle_9
- `emperor` : aic_eagle_9, aic_rhead_3, aic_rhead_4, emperor_1, marcus_7, roman_0, roman_2, roman_3, roman_4
- `gladiator` : aic_gladi_4
- `head` : aic_philo_7, aic_rhead_1, aic_rhead_2, aic_rhead_3, aic_rhead_4, aic_rhead_6, aic_stoic_1, emperor_1, marcus_7, philo_1, philo_5, philo_6, roman_0, roman_2, roman_3, roman_4, roman_5
- `hero` : aic_battle_8, aic_bronzefig_2, aic_herc_3, aic_herc_9, goltz_0, goltz_3, herc_0, herc_1, hercprint_7
- `horse` : aic_armr_1, aic_death_1, aic_horse_1, aic_horse_3, aic_horse_4, aic_horse_9
- `lion` : aic_horse_8, aic_lion_0, aic_lion_1, aic_lion_2, greek_0, lionfight_1
- `milo` : milo_4
- `old` : aic_athl_5, aic_philo_5, aic_philo_7, aic_stoic_2, aic_stoic_4, philo_1, roman_5
- `philosopher` : aic_athl_5, aic_bronzefig_5, aic_colos_1, aic_philo_5, aic_philo_7, aic_stoic_1, aic_stoic_2, aic_stoic_4, bronze_2, philo_1, philo_2, philo_5, philo_6, roman_5
- `prison` : aic_ruins_2, aic_ruins_6, aic_ruins_7, titan_0
- `ruins` : aic_colos_8, aic_ruins_0, aic_ruins_1, aic_ruins_2, aic_ruins_7, aic_ruins_8, aic_temple_0, aic_temple_2, aic_temple_8
- `seneca` : aic_stoic_1, aic_stoic_2, aic_stoic_4
- `silhouette` : protes_0_sil
- `spartan` : aic_spart_0
- `storm` : aic_mount_9, aic_sea_0
- `strength` : aic_athl_4, aic_battle_8, aic_battle_9, aic_bronzefig_2, aic_herc_3, aic_herc_9, aic_lion_0, aic_wrest_4, atlas_1, diad_2, goltz_0, goltz_3, herc_0, herc_1, hercprint_7, labors_0, lionfight_7
- `struggle` : aic_battle_6, aic_battle_8, aic_battle_9, aic_herc_0, aic_herc_9, aic_horse_1, aic_horse_8, aic_lion_0, aic_mount_9, aic_ruins_5, aic_warr_8, aic_wrest_4, labors_0, labors_3, labors_6, lionfight_1, lionfight_7, milo_4, sarc_6, titan_2
- `time` : aic_colos_1, aic_colos_8, aic_ruins_0, aic_ruins_1, aic_ruins_8, aic_skull_0, aic_temple_0, aic_temple_2, aic_temple_8, hourglass_3, melen_0, skull_1, titan_0
- `warrior` : aic_armr_1, aic_armr_3, aic_armr_4, aic_armr_5, aic_armr_9, aic_atlas_2, aic_battle_4, aic_gladi_4, aic_helm_1, aic_helm_3, aic_helm_5, aic_helm_6, aic_helm_7, aic_helm_9, aic_herc_5, aic_shield_2, aic_shield_6, aic_swd_3, aic_swd_4, aic_swd_7, aic_swd_8, aic_warr_2, armor_0, armor_7, battle_4, battle_6, helmet_0, helmet_3, helmet_6, hourglass_3, protes_0, sword_2, sword_4
- `weapon` : aic_armr_8, aic_swd_3, aic_swd_4, aic_swd_7, aic_swd_8, sword_2, sword_4
- `weight` : atlas_1, titan_2
- `youth` : aic_rhead_1, aic_rhead_2, aic_rhead_4, aic_spart_0, athlete_1, roman_0

Si une histoire demande une image absente (ex. un objet précis), réutiliser les tags existants plutôt que d'en télécharger : la DA et la qualité des détourages ont été validées sur cette banque.
