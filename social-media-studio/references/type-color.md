# Type and color decisions

Use approved fonts and colors first. These are starting combinations to audition when no identity exists. Check availability, glyph coverage and use rights before delivery. Never imply fonts are bundled.

| Mood | Arabic display | English display | Arabic / English supporting text |
|---|---|---|---|
| Quiet fragrance editorial | Amiri Bold | Cormorant Garamond Semibold | Noto Sans Arabic / Source Sans 3 |
| Architectural clarity | IBM Plex Sans Arabic Medium | IBM Plex Sans Medium | Same families regular |
| Friendly kitchen | Cairo Bold | Nunito Sans ExtraBold | Cairo / Nunito Sans |
| Technical motion | Noto Kufi Arabic Bold | Space Grotesk Bold | Noto Sans Arabic / Inter |

For a 1080px wide canvas try 100px display, 56px supporting copy and 48px action. At a 320px preview those become roughly 30, 17 and 14px. Adjust for actual glyphs. Start English headline leading at 1.05 and Arabic at 1.45. Match perceived weight and occupied area across scripts. Avoid synthetic bold, compressed Arabic, artificial tracking and cropping marks. Test “تَفاصيل تُرى” alongside “Details in focus” and an isolated model code such as X7. Inspect ligatures and numerals in the actual export. If one edition spills, rebalance the line endings independently before changing the scale. Keep a number with its unit.

## Working swatches
| Category | Ink | Paper | Accent | Use |
|---|---|---|---|---|
| Luxury | #302133 | #FAF3E6 | #B88955 | Foil edge or hairline |
| Property | #183B38 | #F1F4ED | #9B7056 | Floorplan marker |
| Restaurant | #521D15 | #FFF1D5 | #ED5B30 | Crop edge or underline |
| Automotive | #F4F8FF | #101B2A | #45D2CE | Directional line |

Use the ink and paper pair for text. Accent is decorative until checked. Keep product colors accurate. Never use color alone to distinguish plans, ingredients or trims. Add labels or symbols.

Use 4.5:1 as a conservative internal floor for all essential copy at mobile size. Compare unrounded results. The [W3C contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) distinguishes large text. A large source file alone does not establish displayed size.

    python scripts/contrast.py "#302133" "#FAF3E6"

For an editable HTML master use a single trusted declaration block such as :root{--ink:#BBBBBB;--paper:#FAF3E6;} and consume both through var() on the text panel. No token overrides or duplicate declarations. Supply approved alternatives in preference order.

    python scripts/contrast.py --revise draft.html v2.html "#302133" "#183B38"

The helper replaces only the ink token if required. Re-render changed work. It cannot see photographs, opacity, blends, gradients, overrides or actual font use. Check the lightest and darkest areas under the text and move to a solid panel when uncertain.
