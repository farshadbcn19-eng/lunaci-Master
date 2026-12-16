# LUNACI · Instagram bridge plan · 17 Dec 2026 – 3 Jan 2027

Purpose: close the silent gap between Ep3 (12 Dec) and Ep4 (8 Jan). Branding only, no sales.
Assets: `social/instagram/2026-12_bridge/`. Videos are local only (gitignored): `Lunaci/bridge/`.
Time zone: Europe/Madrid.

| Date | Format | Asset | Status |
|---|---|---|---|
| Fri 18 Dec, 20:00 | Reel 21 s | `LUNACI_Recap_Ep1-3_2026-12-18_v2.mp4` | v2 for review |
| Sun 20 Dec | Story + question sticker | `LUNACI_2026-12-20_story_question.png` | Ready |
| Mon 21 Dec | Single photo (AI) | `LUNACI_2026-12-21_photo_optionA.jpg` / `optionB.jpg` (Seedream 5.5, history 7Z9bwix6cdbXCEdq2NbM) | Choose A/B |
| Thu 24 Dec | Post | `LUNACI_2026-12-24_holiday.png` | Ready |
| Sun 27 Dec | Story + question sticker | `LUNACI_2026-12-27_story_question.png` | Ready |
| Wed 30 Dec, 20:00 | Reel 10 s | `LUNACI_Teaser_Ep4_2026-12-30.mp4` | Ready |
| Thu 31 Dec | Post | `LUNACI_2026-12-31_yearend.png` | Ready |
| Fri 1 Jan | Story | `LUNACI_2027-01-01_story_newyear.png` | Ready |
| Sat 2 + Sun 3 Jan | Story (countdown) | `LUNACI_2027-01-02_story_countdown.png` | Ready |

## Captions

**18 Dec · Recap reel**
ES: Tres episodios. Una ciudad. Una mujer que vuelve a lo que siempre fue suyo. Episodio 4, viernes 8 de enero, 20:00.
EN: Three episodes. One city. A woman returning to what was always hers. Episode 4, Friday 8 January, 20:00.
Película generada con IA, con LUNA, la musa digital oficial de LUNACI. · AI-generated film featuring LUNA, the official digital muse of LUNACI.
#LUNACI #TheLunaciUniverse #Barcelona #VAQAR
Native AI label: ON.

**21 Dec · Barcelona night photo**
ES: La noche más larga. La luz vuelve, sin prisa.
EN: The longest night. The light returns quietly.
Imagen generada con IA. · AI-generated image.
#LUNACI #Barcelona
Native AI label: ON.

**24 Dec · Holiday card**
ES: Bon Nadal. Felices fiestas. Que estos días sean tranquilos.
EN: Merry Christmas. May these days be quiet.
#LUNACI #Barcelona

**30 Dec · Ep4 teaser reel**
ES: Hay cosas que nunca se perdieron. Episodio 4 · El archivo. Viernes 8 de enero, 20:00.
EN: Some things were never lost. Episode 4 · The archive. Friday 8 January, 20:00.
Película generada con IA, con LUNA, la musa digital oficial de LUNACI. · AI-generated film featuring LUNA, the official digital muse of LUNACI.
#LUNACI #TheLunaciUniverse #Barcelona
Native AI label: ON.

**31 Dec · Year-end post**
ES: Lo que importa no se anuncia. Se recuerda. Gracias por estar aquí en 2026.
EN: What matters is not announced. It is remembered. Thank you for being here in 2026.
#LUNACI #VAQAR

## Production notes
- Teaser built from raw Ep4 shots (shot 1, shot 3), not the final cut: the final has a burned-in line ("Dad was right…") that would spoil Ep4. No product shown.
- Recap reuses Ep4 alternate music A (zero cost); teaser uses approved Ep4 music B (the Ep4 theme).
- Question stories: add the IG question sticker in the empty space. Dec 27 question differs from the Jan 31 one.
- Captions avoid "permiso/permission" framing (VAQAR Locked Definition). Native Spanish review still recommended.

## Recap reel v2 (16 Dec, after founder review)
- v1 rejected: Ep2 shot used a rejected take with a skirt (Ep2 lock: Luna always trousers, never skirt); music too sad; weak hook.
- Hook checked with instagram-agent `ig-reel` hookscore: "Before you watch episode 4 on Friday, watch this." 84.4 STRONG (v1 hook "Episode 1. The return." 48.2). On screen: «ANTES DEL VIERNES: MIRA ESTO».
- Beat sheet (`beats.py`): 9 beats, ~21 s, every beat ≤3 s, loop on "episode 4 / Friday". All text inside the safe zone (y 230–1440, right 230 px clear).
- Ep2 Luna shot replaced with OpenArt clip d5777feb (black suit, cream satin top, black trousers).
- New music: OpenArt text-to-music history xIHaf8MxfhGrCxjwyvts (80 credits), pizzicato strings + piano, ~108 BPM, major-key Spanish colour. Local copy `Lunaci/bridge/Recap_Music_v2.mp3`.
- Reach baseline (Windsor, 16 Dec): Ep1 352 · Ep2a 348 · Ep2b 317 · Ep3 206 · repost 53. Estimate for the recap: 200–350 (no tool predicts views; hookscore only screens hook quality).
