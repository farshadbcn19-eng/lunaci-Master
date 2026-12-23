# LUNACI · Instagram plan · 17 Dec 2026 – 1 Jan 2027

Purpose: close the silent gap between Ep3 (12 Dec) and Ep4 (8 Jan). Branding only, no sales.
Assets: `social/instagram/2026-12_bridge/`. Videos are local only (gitignored): `Lunaci/bridge/`.
Time zone: Europe/Madrid.

**Changed 16 Dec (founder decision): one new episode every Friday, no gaps.** Ep4 moves from 8 Jan to 18 Dec.

**Changed 19 Dec (founder decision):** Ep5 moves from Fri 25 to **Mon 21 Dec, 20:00** because of Christmas and the January holidays. More Reels follow before the next episode, so no Ep6 date is announced yet. Full weekly schedule: `social/instagram/LUNACI_IG_Weekly_Episodes_S1.md`.

**Changed 23 Dec (founder decision):** from Sat 26 Dec this table is replaced by `LUNACI_IG_Plan_v3_2026-12-26_to_2027-01-31.md`. Ep6 «La llamada» published 25 Dec; Ep7 «El oficio» 1 Jan. The 30 Dec short reel becomes a 2-slide carousel.

| Date | Format | Asset | Status |
|---|---|---|---|
| Thu 17 Dec | Story 21 s (recap Ep1–3) | `LUNACI_Story_Recap_Ep1-3_2026-12-17.mp4` | Ready |
| Fri 18 Dec, morning | Story 10 s (Ep4 teaser, "Hoy · 20:00") | `LUNACI_Story_Teaser_Ep4_2026-12-18.mp4` | Ready |
| **Fri 18 Dec, 20:00** | **Reel · Episode 4 «El archivo»** | `Lunaci/ep4/LUNACI_Ep4_El_Archivo_v7.mp4` (43.5 s, 1080×1920) | v7 for review (v6 34 s kept as fallback) |
| **Sat 19 Dec, 13:00** | Story · Ep4 still + link sticker to the Ep4 Reel | `LUNACI_2026-12-19_story_1_ep4_archivo.png` | Ready |
| **Sat 19 Dec, 19:00** | Story · Ep5 teaser, new date + countdown sticker (Mon 21, 20:00) | `LUNACI_2026-12-19_story_2_teaser_ep5_lunes.png` | Ready |
| Sun 20 Dec, 12:00 | Story + question sticker | `LUNACI_2026-12-20_story_question.png` | Ready |
| **Sun 20 Dec, 19:00** | Story video 8.7 s · Ferrer's line → Luna → «Mañana · 20:00» + countdown sticker | `Lunaci/bridge/LUNACI_2026-12-20_story_teaser_ep5_lunes.mp4` | Ready |
| **Mon 21 Dec, 20:00** | **Reel · Episode 5 «La visita»** + 5 stories (`Lunaci/ep5/stories/`) | `Lunaci/ep5/LUNACI_Ep5_La_Visita_v2.mp4` | v2 delivered |
| Wed 23 Dec | Single photo (AI), moved from Mon 21 | `LUNACI_2026-12-21_photo_optionA.jpg` / `optionB.jpg` | Choose A/B |
| Thu 24 Dec | Holiday post | `LUNACI_2026-12-24_holiday.png` | Ready |
| ~~Thu 24 Dec~~ | ~~Story teaser Ep5 «Viernes, 20:00»~~ | `LUNACI_2026-12-24_story_teaser_ep5.png` | **Cancelled: Ep5 moved to Mon 21** |
| Sun 27 Dec | Story + question sticker | `LUNACI_2026-12-27_story_question.png` | Ready |
| Wed 30 Dec | Short reel from Ep5 | — | To build |
| Thu 31 Dec | Post + story teaser Ep6 | `LUNACI_2026-12-31_yearend.png`, `LUNACI_2026-12-31_story_teaser_ep6.png` | Ready |
| Fri 1 Jan | Story (morning) + **Reel · Episode 6 «El oficio», 20:00** | `LUNACI_2027-01-01_story_newyear.png` | Story ready; Ep6 to produce, ready by 30 Dec |

Videos are local only (gitignored): `Lunaci/bridge/`.

## Captions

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

## Recap v3 → story (16 Dec)
- The 21 s recap is a **story** on 17 Dec, not the Friday reel. Friday reel is always a full episode. End card now reads «Viernes 18 de diciembre · 20:00».
- The 10 s Ep4 teaser is a **story** on 18 Dec morning, end card «Hoy · 20:00». The Dec 30 teaser reel and the 2–3 Jan countdown story are cancelled.
- Ep4 caption: see `Lunaci/LUNACI_Season1_Ep4-7_Story_Outline_2027-01.md`, episode 4.
