# Art direction and production

Start from the brand's actual materials. Extract two stable cues such as crop and type scale. Identify the image that proves the idea. A bakery can show the crumb at actual slice scale. A booking service can show the exact choice a customer makes. For abstract benefits use a concrete sequence or comparison. Avoid unrelated decoration.

Sketch a focal point, headline zone, proof and brand placement. Choose a dominant element, a quieter supporting scale and a consistent alignment edge. Reserve the highest contrast for what must be seen first. Sample colors from the approved palette. Check text over the brightest and darkest parts of photography. Move copy into quiet space before adding a scrim. Test at phone width.

For generated imagery specify subject, precise action, setting, lens viewpoint, light direction, material detail, palette, negative space and crop. Example — overhead studio photo of a folded indigo linen napkin on warm limestone, hard morning light from left, visible woven fibers, napkin in lower left, upper right clear for Arabic copy, portrait crop, no lettering. Preserve actual packaging with approved source imagery. Add typography and logos separately.

Use connected Canva or Figma tools when requested and accessible. Keep imagery, text and marks editable on named layers, duplicate before revising originals, and check exports. Otherwise author self-contained HTML/CSS or SVG. For video use an available editor or renderer with the shot plan in channels.md. Record any missing media.

## Browser export
Start with 1080 × 1350 for portrait feed or 1080 × 1920 for vertical video when appropriate. These are working canvases. Verify current official placement specifications and interface overlays before trafficking. Recompose each crop.
Create a trusted static HTML document with zero body margin, one fixed-size #artboard and data-check on each critical text or logo block. Embed media and fonts or use installed fonts. No page scripts. Use Python with Playwright and Chromium, or add --channel msedge for installed Edge.

    python scripts/render.py post.html post.png 1080 1350

The helper checks size, marked bounds and overflow. It cannot detect all overlaps, font substitutions or platform overlays. Inspect the PNG. Deliver editable source alongside the export. If the browser is unavailable supply the standalone HTML and explain the unverified export.
