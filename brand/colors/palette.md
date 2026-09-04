# BUDE MADE — Color Palette & System Tokens

The BUDE MADE color architecture balances industrial precision, deep midnight tech foundations, and vibrant electric illumination. All values are sourced from the official brand concept board.

---

## 🎨 Primary Color Palette

### 1. Midnight Navy (Foundation Dark)
- **HEX:** `#061D2E`
- **RGB:** `6, 29, 46`
- **HSL:** `206°, 77%, 10%`
- **CMYK:** `87, 37, 0, 82`
- **Role:** Primary background for dark mode, hero sections, solid identity lockups, and app icon backgrounds.

### 2. Cobalt Blue (Structural Core)
- **HEX:** `#1F4FE6`
- **RGB:** `31, 79, 230`
- **HSL:** `226°, 81%, 51%`
- **CMYK:** `87, 66, 0, 10`
- **Role:** Anchor color for badges, active states, key brand geometry, cards, and the flat vector logo.

### 3. Electric Blue (Dynamic Energy)
- **HEX:** `#008DF1`
- **RGB:** `0, 141, 241`
- **HSL:** `205°, 100%, 47%`
- **CMYK:** `100, 41, 0, 5`
- **Role:** Interactive elements, gradient stops, links, high-impact focal points, and 3D hero mark highlights.

### 4. Cyan Accent (Precision Edge)
- **HEX:** `#00C9C8`
- **RGB:** `0, 201, 200`
- **HSL:** `180°, 100%, 39%`
- **CMYK:** `100, 0, 1, 21`
- **Role:** Glow accents, CAD highlights, technical callouts, secondary highlights, and digital edge details.

### 5. White
- **HEX:** `#FFFFFF`
- **RGB:** `255, 255, 255`
- **HSL:** `0°, 0%, 100%`
- **CMYK:** `0, 0, 0, 0`
- **Role:** Primary text on dark backgrounds, monochrome logo variant, and pure light surfaces.

### 6. Soft Background
- **HEX:** `#F7F9FC`
- **RGB:** `247, 249, 252`
- **HSL:** `216°, 56%, 98%`
- **CMYK:** `2, 1, 0, 1`
- **Role:** Light mode primary background, card surfaces, and content containers.

---

## 🌓 Supporting & Neutral Palette

| Token Name | HEX | RGB | Use Case |
| :--- | :--- | :--- | :--- |
| **Deep Space** | `#020617` | `2, 6, 23` | Deepest contrast background / footer |
| **Slate 800** | `#1E293B` | `30, 41, 59` | Surface cards, borders, dividers in dark mode |
| **Slate 500** | `#64748B` | `100, 116, 139` | Secondary typography, captions, metadata |
| **Slate 200** | `#E2E8F0` | `226, 232, 240` | Subtle borders in light mode |
| **Soft Background** | `#F7F9FC` | `247, 249, 252` | Light mode primary background |
| **Pure White** | `#FFFFFF` | `255, 255, 255` | Primary text in dark mode / pure light surface |

---

## 🚦 Functional Colors

These are used for semantic UI feedback across all BUDE MADE touchpoints.

| Token Name | HEX | RGB | Use Case |
| :--- | :--- | :--- | :--- |
| **Success** | `#22C15E` | `34, 193, 94` | Order confirmed, file verified, action complete |
| **Warning** | `#F59E0B` | `245, 158, 11` | Stock low, expiring offers, pending review |
| **Error** | `#EF4444` | `239, 68, 68` | Failed uploads, payment errors, validation issues |
| **Info** | `#0EAFE9` | `14, 175, 233` | Tooltips, informational banners, onboarding hints |
| **Neutral** | `#647488` | `100, 116, 136` | Disabled states, placeholder text, muted labels |

---

## 🌈 Official Brand Gradients

### 1. Signature Bude Flow (Hero & 3D Accent)
- **CSS:** `linear-gradient(135deg, #00C9C8 0%, #008DF1 50%, #1F4FE6 100%)`
- **Use:** Buttons, hero titles, 3D accent rim lights, verification badges.

### 2. Midnight Depth (Surfaces & Cards)
- **CSS:** `linear-gradient(180deg, rgba(30, 41, 59, 0.7) 0%, rgba(6, 29, 46, 0.95) 100%)`
- **Use:** Glassmorphism card surfaces, dialog overlays, dropdown containers.

### 3. App Icon Gradient
- **CSS:** `linear-gradient(180deg, #008DF1 0%, #061D2E 100%)`
- **Use:** App icon background, splash screens, mobile surfaces.

---

## ♿ Accessibility & Contrast Standards

- White (`#FFFFFF`) on Midnight Navy (`#061D2E`): **Contrast Ratio 17.2:1 (AAA Pass)**
- Cyan Accent (`#00C9C8`) on Midnight Navy: **Contrast Ratio 8.1:1 (AAA Pass)**
- Midnight Navy on Soft Background (`#F7F9FC`): **Contrast Ratio 16.5:1 (AAA Pass)**
- Error Red (`#EF4444`) on White: **Contrast Ratio 3.9:1 (AA Large Text Pass)**
- Success Green (`#22C15E`) on White: **Contrast Ratio 3.4:1 (AA Large Text Pass)**

---

## 🎨 CSS Custom Properties

```css
:root {
  /* Primary */
  --color-midnight-navy: #061D2E;
  --color-cobalt-blue: #1F4FE6;
  --color-electric-blue: #008DF1;
  --color-cyan-accent: #00C9C8;
  --color-white: #FFFFFF;
  --color-soft-bg: #F7F9FC;

  /* Functional */
  --color-success: #22C15E;
  --color-warning: #F59E0B;
  --color-error: #EF4444;
  --color-info: #0EAFE9;
  --color-neutral: #647488;

  /* Gradients */
  --gradient-bude-flow: linear-gradient(135deg, #00C9C8 0%, #008DF1 50%, #1F4FE6 100%);
  --gradient-midnight-depth: linear-gradient(180deg, rgba(30, 41, 59, 0.7) 0%, rgba(6, 29, 46, 0.95) 100%);
  --gradient-app-icon: linear-gradient(180deg, #008DF1 0%, #061D2E 100%);
}
```

---

© 2026 Bude Global Enterprise. All rights reserved.
