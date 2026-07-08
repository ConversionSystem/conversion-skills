# WordPress field map

How a markdown deliverable maps to WordPress fields, block conversion notes, and the JSON-LD skeleton. A connector may only create or update a DRAFT post; publishing is a separate human act.

## Markdown to WP fields

| markdown / frontmatter | WordPress field |
|---|---|
| H1 / `title` | post title |
| body after H1 | post content (blocks) |
| `slug` | post slug |
| `excerpt` or first paragraph | excerpt |
| `category` | category (create if missing, or leave for the human) |
| `tags` | post tags |
| `meta_description` | SEO plugin meta description field |
| `featured_image` | featured image (media id, uploaded separately) |
| status | always `draft` on write |

## Block conversion notes
- Headings map to core/heading blocks; keep the H1 as the post title, start body at H2.
- Lists map to core/list; preserve ordered vs unordered.
- Code fences map to core/code.
- Images map to core/image; upload the media first, reference by id, set alt from the markdown alt.
- Blockquotes map to core/quote. Tables map to core/table.
- Strip any raw HTML the source did not intend as content.

## JSON-LD skeleton (Article / BlogPosting)
Emit as a script block or via the SEO plugin's schema field. Fill only fields backed by real data; omit the rest.

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "{post title, <= 110 chars}",
  "description": "{meta description}",
  "author": { "@type": "Person", "name": "{author}" },
  "publisher": { "@type": "Organization", "name": "{site name}" },
  "datePublished": "{ISO date, set when the human publishes}",
  "dateModified": "{ISO date}",
  "image": "{featured image URL}",
  "mainEntityOfPage": "{canonical URL}"
}
```

Never invent an author, a date, or an image URL. If a field has no real value, leave it out.
