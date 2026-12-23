---
name: unslop-launch-check
description: Use before a site or app goes live, or when adding forms, sign-up, analytics, cookies, payments or third-party embeds, or when asked about privacy policy, terms, consent, accessibility or legal compliance.
---

# Launch check

Run this before publishing. It finds what could get the site in legal trouble and fixes what can be fixed in the product. It is not legal advice: anything written here is a first draft for a lawyer to review.

## Steps

1. **Inventory.** List every place the site collects personal data (forms, sign-up, checkout, chat), every cookie, and every third party that receives data (analytics, payments, email, embeds, hosting).
2. **Pages.** Make sure these exist and are linked in the footer: privacy policy, terms of service, cookie policy, refund or cancellation policy (if anything is sold) and business details. Draft any missing page from the inventory, and mark it "Draft, needs legal review".
3. **Consent.** Add a cookie banner where Decline is as easy as Accept, keep non-essential scripts off until opt-in, add a consent line and privacy link next to every submit button, and make marketing email a separate unticked checkbox.
4. **Data.** Remove form fields the feature doesn't use. Flag any sensitive data (health, children, ID numbers, card numbers).
5. **Embeds and analytics.** Load them after consent or behind click-to-load placeholders. Prefer privacy-friendly analytics.
6. **Accessibility.** Alt text, 4.5:1 contrast, keyboard-usable forms with labels and visible focus, specific button labels.
7. **Content honesty.** Remove fake or placeholder reviews, testimonials, ratings and logos. Back up or remove claims like "#1" or "guaranteed". Check that every image is licensed.
8. **Laws.** Based on where users are and what data is handled, list the laws that likely apply (see legal-compliance.md) and any other risks specific to this product.
9. **Report.** Give a short list: fixed in the product, drafted and needing legal review, and open questions for the owner.

## Reference file

- legal-compliance.md: the full checklist with details.
