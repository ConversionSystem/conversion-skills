# Image targets

Format, size, dimension, loading, and alt-text rules for on-page images. Apply per image role.

## Format
- Photographs and complex images: WebP or AVIF, with a JPEG fallback for old browsers.
- Flat graphics, logos, icons: SVG where possible, else PNG.
- Never ship a raw camera JPEG or PNG screenshot without compression.

## Size budgets by role

| role | max weight | notes |
|---|---|---|
| hero / above the fold | 150 KB | this is the LCP candidate; keep it lean and preload it |
| in-content illustration | 80 KB | serve responsive sizes with `srcset` |
| thumbnail / avatar | 20 KB | small intrinsic dimensions, never a downscaled large file |
| logo / icon | 10 KB | SVG preferred, no weight worry when vector |
| background / decorative | 100 KB | mark decorative, empty alt |

## Dimensions
- Serve at the displayed size (plus 2x for retina), never a 4000px file rendered at 400px.
- Always set explicit `width` and `height` (or `aspect-ratio`) so the layout does not shift.

## Loading
- Above-the-fold hero: eager, and `fetchpriority="high"` (or a preload). Do not lazy-load the LCP image.
- Everything below the fold: `loading="lazy"`.

## Alt text
- Length: roughly 5 to 15 words. A sentence, not a keyword list.
- Describe the function or content, not "image of".
- Decorative images: empty alt (`alt=""`) so screen readers skip them.
- Never stuff keywords; one natural mention if the image genuinely depicts the subject.
