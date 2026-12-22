# Source 02: Why buttons look cheap (four-layer button depth)
Code with Ania Kubow reel (Oct 2026). A flat button with one drop shadow next to a "premium SaaS" button built from four shadows plus a gentle gradient.

## Principle
Premium buttons simulate a light source above. Shadows are not just darkness: some layers are light.

## The recipe (adapt colors to the brand primary)
.btn {
  background: linear-gradient(#7c7cff, #5b5bf0);   /* top slightly lighter than base */
  box-shadow:
    inset 0 1px 0 #ffffff59,      /* 1 top light: thin white highlight on the top inner edge */
    inset 0 -2px 0 #0003,         /* 2 bottom shade: dark band on the bottom inner edge, gives thickness */
    0 1px 2px #0006,              /* 3 contact: tight dark shadow where it touches the page */
    0 8px 24px -6px #5b5bf099;    /* 4 glow: soft diffuse shadow tinted in the button's own color */
}
.btn:active {
  translate: 0 1px;
  box-shadow: inset 0 2px 4px #0004;   /* pressed: sinks 1px, light flips to an inner shadow */
}
