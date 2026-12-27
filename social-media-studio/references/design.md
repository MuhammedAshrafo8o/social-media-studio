# Designing posts that belong to one brand

## Choose a visual idea
For a fresh direction, sketch two genuinely different thumbnails internally. Change the way the viewer understands the message, not just the styling. For a pottery class, one route could show a finished bowl with a thumbprint as the maker's signature. A second could show the same piece in three stages to reassure beginners. Choose the first for a gift campaign and the second for an introductory class. Reject any route whose proof requires unavailable imagery or unsupported claims. Follow approved art direction when it already exists.

Translate the chosen idea into one repeated visual rule. For the beginner sequence, keep the camera overhead, register the clay center on the same axis and let the changing rim carry the story. Test the silhouette with text hidden. Then hide the image and check whether the headline still names a specific benefit. Restore both and remove duplicated explanations.

## Make a reusable master
For recurring posts fill templates/master.md in the client's own project. Use approved identity details first. Mark proposed choices provisional. In Canva or Figma lock stable layers and name editable ones by purpose. In HTML use custom properties for stable values and real text for replaceable copy. Keep a pristine master and create instances from it.

Pick the smallest useful family. Try these starting compositions and adapt to the brief.
- Product reveal — place the product across two thirds of the frame with a quiet edge facing the headline. Keep packaging intact. If the image is busy, switch to a solid caption band.
- Evidence — make one verified comparison dominant. Align subjects to the same baseline and scale, label both and keep source and time period legible. If the source needs a paragraph, move the explanation into a follow-up card.
- Event — lead with the activity, group date and venue into one reading unit, then show the booking action. Let the longest venue name set the width. Keep essential terms inside the canvas.
- Educational sequence — alternate an overview with a close detail, diagram or worked example. Keep step numbers and the series mark stationary. Vary the scale when the story changes.

Stress-test with the longest actual title, a short title, Arabic with diacritics and an isolated Latin code. Check the narrowest crop. Rebreak by meaning, shorten without changing claims, or switch composition before reducing type. Reposition the text zone for RTL without flipping photographs or wordmarks.

## Build the carousel
Keep one editable sequence using templates/cards.csv, one row per card and locale. Edit this source and regenerate affected outputs together. Preserve the requested count. For a flexible brief, cut cards that introduce no new decision, evidence or action.
1. Cover — promise a concrete outcome and show enough of the subject to identify it.
2. Second entry — make the first useful demonstration stand alone for someone who missed the cover.
3. Middle — show a sequence, comparison or objection with a visible payoff. Never invent a quote or data point to fill a slot.
4. End — resolve the opening promise before the action. A short sequence may combine roles.
Write alt text per card in its language. Include essential wording and the visual information needed to understand it. Omit decorative detail. Keep filenames zero-padded and ordered by reading sequence in both languages.

## Review the set
With exported PNGs, run the optional local helper once per locale with files in explicit order. It embeds the images in an offline HTML page. Keep client previews private.

    python scripts/proof.py review-ar.html 01-ar.png 02-ar.png 03-ar.png

Inspect the page at 320px card width, then open each card at full detail. Check the first thing seen, repetition, alignment drift, accidental image crops, line breaks, Arabic joins, contrast and action clarity. Read the second card alone. Compare language editions for equivalent meaning and visual priority. Correct the biggest problem in the master or card source, regenerate and inspect again. The page flags mixed dimensions and repeated files. It does not score design quality. If rendering is unavailable, walk through these checks on the storyboard and mark visual checks pending.
