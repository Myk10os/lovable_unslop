---
name: unslop-direction
description: Use when starting a new app, landing page, homepage or brand, or when redesigning a page's overall look. Sets the concept, brand kit, color tokens, type and layout before any components are built.
---

# Design direction

Use this before building or restyling a whole page. The goal is a page that looks like a specific brand made it, not a template.

## Steps

1. **Research first.** Name 3 to 5 real, well-designed sites of the same page type. Note how each handles the hero, proof, layout, type and imagery. Galleries that help are listed in references.md.
2. **Write the direction** in five lines: product, character (concrete words, never clean, modern, sleek, minimal or premium), world, moments (where the rich color goes), signature (one detail only this product has). See patterns.md. Then **pick one concept** tied to what the product does (a road atlas for a car brand, an instrument panel for a CRM, a gallery wall for an art site). Write it in one sentence and let it decide the hero and the signature interaction.
3. **Write the mini brand kit** into index.css and tailwind config before building sections:
   - One signature color plus two neutrals, mapped to semantic tokens (--primary, --background, --card, --muted, --border, --foreground, --muted-foreground, plus --fill and --icon if needed). See color.md.
   - One display font and one body font, with a letter-spacing scale per heading size (big display slightly tighter, small titles slightly looser, body at 0). See typography.md.
   - One shape or motif taken from the logo mark, reused in dividers, crops or banners. See icons-imagery.md.
4. **Plan the sections** from patterns.md. For each section, decide the one thing it must say and make sure no other section repeats it.
5. **Set hierarchy** on every screen: one solid primary action, quieter secondary and tertiary actions. See hierarchy.md.
6. **Lay out with spacing, not boxes.** Tight gaps inside a group, clearly larger gaps between groups. Cards only where they do a job. See layout.md.
7. **Run the pile-up test** from the project instructions, then /unslop-audit for a full check.

## Defaults when the user gives no direction

- Background: off-white (#F2F3F1 range) or near-black (#111315 range). Not cream, not pure white.
- Accent: one saturated color with at least 4.5:1 contrast for white text on it.
- Display font: a characterful grotesk or a wide grotesk (Archivo, Familjen Grotesk, Schibsted Grotesk). Body: Geist or a similar neutral sans. Avoid Instrument Serif and the single italic serif word.
- Imagery: real photography or a drawing that expresses the concept. Never 3D blobs, gradient meshes or blurry glows.

## Reference files

- typography.md: font pairing, headline style, numbers
- color.md: tokens, accent use, surfaces, shadows
- layout.md: alignment, grouping, containers, proportion
- hierarchy.md: button levels and emphasis
- icons-imagery.md: icons, photos, brand marks
- patterns.md: landing page sections, dashboards, conversion screens
- references.md: where to find real examples
