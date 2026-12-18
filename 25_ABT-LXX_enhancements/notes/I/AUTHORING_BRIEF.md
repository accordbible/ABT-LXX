# I — Imagery & Figures (❦) — Authoring Brief

## Purpose
Unlock the Bible's images for readers who do not share the ancient world: what the image IS, where it comes from, how it works, what insight it carries — and one modern parallel that makes it land today.

## What qualifies
Metaphors, similes, personifications, conventional images and figurative scenes: shepherd/sheep, rock/crag/refuge, water/rain/dew, vine/vineyard/branch, yoke, foundation/cornerstone, light/darkness, wing/shadow of the wing, birth-pains, potter/clay, refiner's fire, winnowing, chaff, root/shoot, wilderness, city-gates, the Lord as warrior, the vine of Egypt, Job's Leviathan/Behemoth poetry, Song's garden imagery — and extended allegories (Ezek 17, Ps 80, Wis 18's personifications).

## Content pattern (each note, 1-3 <p> paragraphs)
1. **The image and its source world**: quote the key Greek image word(s) verbatim from the DB; name the concrete world behind it (rock = Judean wadi caves as actual hideouts; shepherd = ANE royal ideology AND daily Palestinian practice; vineyard = terraced hillside farming still visible today).
- For Psalms/poetry: how Hebrew parallelism and imagery-pairs carry the thought; what the image gains/loses in translation.
2. **How the figure works + the insight it carries**: what the image asserts that a plain statement would not (a refiner's *waits watching* — judgment as attentive process; "shadow of your wing" — covenant protection with intimacy, not just shelter).
3. **Modern parallel**: one careful analogy from ordinary modern life (GPS-dependence, umbrella vs tornado shelter, corporate mergers for grafting imagery). Analogy must clarify, not domesticate — flag where the ancient image outruns the modern one ("no modern equivalent carries the covenant overtones of yoke-tossing").
4. Where a figure crosses books (Ps 118's cornerstone → Isa 28 → NT), note the canonical trail briefly — but NT citation detail belongs to ✚ X notes.

## Hard rules
- Greek quoted verbatim from `21_new_lxx_updates/morphologyLXX.sqlite` (`morphology`, `Source='main'`, that book) — programmatic extraction with unaccented anchors.
- Verse-anchored (`{"book":B,"notes":[{"c":int,"v":int,"id":"I1","note":"<p>…</p>"}]}`); id `I<int>` unique per (c,v).
- Tags `<p><b><i>` only, balanced; no entities, `&`, Cyrillic, `<ref>`/`bn(`/`onclick`/`<sup>`.
- **NO TRIM** — full notes; multiple `<p>` fine; TC stage must carry every point.
- Modern parallels are illustrations, never replacements: always return from the analogy to the ancient world's own frame.
- Marvel book numbering; display authority `ABT-LXX.bible`.

## Overlap discipline
✧ H owns doctrine; ⌂ B owns events/archaeology; ✎ E owns grammar; ⊕ G owns lexemes. I owns the *figure* — its world, mechanics, and insight. A vineyard verse may carry B (farming), G (γεωργέω), H (Israel as vineyard) and I (how the allegory works) without collision, but avoid duplicating another type's full content: reference it.
