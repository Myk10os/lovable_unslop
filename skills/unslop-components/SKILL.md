---
name: unslop-components
description: Use when building or fixing individual UI components such as buttons, forms, inputs, code entry, cards, lists, modals, navigation, KPI tiles or logo lockups.
---

# Components

Build each component so it carries only what helps the user decide or act, and so it reports its own state.

## Rules that apply to every component

- Colors come from semantic tokens only. No hex values or raw palette classes inside components.
- The primary button gets the full finish (four-layer shadow tinted in its own color, subtle top-to-bottom gradient, 1px pressed state). Secondary and tertiary buttons stay flatter.
- A button reports its own state in place: idle, then busy with an inline spinner, then success, then idle. Fixed width, locked while busy, no duplicate toast.
- Match the input to the data: a dial for a bounded number, segmented control for 2 to 4 options, chips for multi-select, a real date picker for dates.
- Forms: visible labels (floating labels are fine), "(optional)" in muted text instead of asterisks everywhere, placeholders that show a real example, inline errors under the field.
- Code entry (OTP): auto-submit on the last digit, paste and SMS autofill (autocomplete="one-time-code"), 3 + 3 grouping, inline error, drawn checkmark on success. No Verify button.
- Cards: title, short subtitle, image, price and one compact action on the price row. Move fine print off the card. No card around an image that already has a tile.
- List rows: name on line one, muted metadata on line two, value on the right. Use a logo, avatar or file type as the row icon, not the same generic icon on every row.
- Nested corners: a button or image inside a card gets inner radius = card radius minus border minus padding (never under half the card radius), so the gap is even round the corner. Far apart, it keeps its own radius.
- Price lists and invoices: right-aligned prices, same decimals on every row, tabular figures, currency once in the header, short labeled groups, a bigger total under a rule.
- KPI tiles: label, big number, delta with what it's compared to. The whole tile is clickable. No per-tile buttons.
- Detail screens for one record: list of records on the left, the selected record in the main area with its name large, its key number big near the title, and the real object shown with the data drawn on it when there is one. Secondary readings go behind tabs. See data-display.md.
- Popups, menus, sheets and drawers that scroll get `overscroll-behavior: contain`, and full-screen modals lock the page scroll while open, so reaching the end never drags the page behind.
- Modals and offers: lead with the value, conditions as small neutral chips, deadline as relative time, a CTA that names the outcome, a quiet "Not now".
- Logo lockups: symbol height a whole multiple of the wordmark height, gap equal to the wordmark height.

## Reference files

- components.md: full rules per component, including the button shadow recipe
- data-display.md: amounts, KPIs, funnels

## Button recipe (adapt colors to tokens)

```css
.btn-primary {
  background: linear-gradient(hsl(var(--primary) / 0.92), hsl(var(--primary)));
  box-shadow:
    inset 0 1px 0 rgb(255 255 255 / 0.35),
    inset 0 -2px 0 rgb(0 0 0 / 0.2),
    0 1px 2px hsl(var(--primary) / 0.5),
    0 8px 24px -6px hsl(var(--primary) / 0.6);
}
.btn-primary:active { translate: 0 1px; box-shadow: inset 0 2px 4px rgb(0 0 0 / 0.25); }
```
