# BUDE MADE — Color Palette & System Tokens

The BUDE MADE color architecture balances industrial precision, confident royal-blue foundations, warm cream highlights, and vibrant electric illumination.

> **Retired 2026-10-13 (owner decision):** Midnight Navy `#061D2E` and Cyan Accent `#00C9C8` (seen rendered as `#01BEB9`) are no longer brand colours and must not be used anywhere — website, app, print or social. Dark grounds are **Royal Blue** with white text; highlights on them are **Light Cream**; text on light grounds is **Ink**.

---

## 🎨 Primary Color Palette

### 1. Royal Blue (Foundation)
- **HEX:** `#4169E1`
- **RGB:** `65, 105, 225`
- **HSL:** `225°, 73%, 57%`
- **CMYK:** `71, 53, 0, 12`
- **Role:** Background for footers, hero and feature bands, solid identity lockups, and app icon backgrounds. Always paired with white text.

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

### 4. Light Cream (Warm Highlight)
- **HEX:** `#FFF8E7`
- **RGB:** `255, 248, 231`
- **HSL:** `43°, 100%, 95%`
- **CMYK:** `0, 3, 9, 0`
- **Role:** Highlights, accent words, prices and secondary text on Royal Blue, and soft glow effects.

### 4a. Interface Blue (Websites and Apps)
- **HEX:** `#0066CC`
- **RGB:** `0, 102, 204`
- **HSL:** `210°, 100%, 40%`
- **Role:** Links, primary buttons and active states on websites and in apps. Chosen by the owner on 2026-12-23 in place of Cobalt Blue for interfaces. The logo files keep their own blues.

### 4b. Terracotta (Secondary)
- **HEX:** `#C2410C`
- **RGB:** `194, 65, 12`
- **HSL:** `17°, 88%, 40%`
- **Role:** The second colour, chosen by the owner on 2026-12-23. Small headings, one highlighted phrase, step numbers and "Get it made" buttons, often on Light Cream. Not for errors, and not for other buttons.

### 4c. Ink (Typography)
- **HEX:** `#111827`
- **RGB:** `17, 24, 39`
- **HSL:** `221°, 39%, 11%`
- **CMYK:** `56, 38, 0, 85`
- **Role:** Body and display text, icons, and monochrome marks on light backgrounds.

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
- **CSS:** `linear-gradient(135deg, #4169E1 0%, #008DF1 50%, #1F4FE6 100%)`
- **Use:** Buttons, hero titles, 3D accent rim lights, verification badges.

### 2. Royal Depth (Surfaces & Cards)
- **CSS:** `linear-gradient(180deg, rgba(30, 41, 59, 0.7) 0%, rgba(65, 105, 225, 0.95) 100%)`
- **Use:** Glassmorphism card surfaces, dialog overlays, dropdown containers.

### 3. App Icon Gradient
- **CSS:** `linear-gradient(180deg, #008DF1 0%, #4169E1 100%)`
- **Use:** App icon background, splash screens, mobile surfaces.

---

## ♿ Accessibility & Contrast Standards

- White (`#FFFFFF`) on Royal Blue (`#4169E1`): **Contrast Ratio 4.9:1 (AA Pass)**
- White on Interface Blue (`#0066CC`): **Contrast Ratio 5.6:1 (AA Pass)**
- White on Terracotta (`#C2410C`): **Contrast Ratio 5.2:1 (AA Pass)**
- Light Cream (`#FFF8E7`) on Royal Blue: **Contrast Ratio 4.6:1 (AA Pass)**
- Ink (`#111827`) on Soft Background (`#F7F9FC`): **Contrast Ratio 16.8:1 (AAA Pass)**
- Error Red (`#EF4444`) on White: **Contrast Ratio 3.9:1 (AA Large Text Pass)**
- Success Green (`#22C15E`) on White: **Contrast Ratio 3.4:1 (AA Large Text Pass)**

---

## 🎨 CSS Custom Properties

```css
:root {
  /* Primary */
  --color-royal-blue: #4169E1;
  --color-cobalt-blue: #1F4FE6;
  --color-electric-blue: #008DF1;
  --color-light-cream: #FFF8E7;
  --color-interface-blue: #0066CC;
  --color-terracotta: #C2410C;
  --color-ink: #111827;
  --color-white: #FFFFFF;
  --color-soft-bg: #F7F9FC;

  /* Functional */
  --color-success: #22C15E;
  --color-warning: #F59E0B;
  --color-error: #EF4444;
  --color-info: #0EAFE9;
  --color-neutral: #647488;

  /* Gradients */
  --gradient-bude-flow: linear-gradient(135deg, #4169E1 0%, #008DF1 50%, #1F4FE6 100%);
  --gradient-royal-depth: linear-gradient(180deg, rgba(30, 41, 59, 0.7) 0%, rgba(65, 105, 225, 0.95) 100%);
  --gradient-app-icon: linear-gradient(180deg, #008DF1 0%, #4169E1 100%);
}
```

---

© 2026 Bude Global Enterprise. All rights reserved.
