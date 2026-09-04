# BUDE MADE — Typography System

Typography in BUDE MADE communicates engineering rigor, modernist geometric clarity, and high-readability across web, mobile, and print. Font selections are sourced from the official brand concept board.

---

## 🔤 Type Families

### 1. Primary Display & Brand Header: **Poppins**
- **Weights:** Bold (700), SemiBold (600), Medium (500), Regular (400)
- **Fallback:** Inter, Montserrat, system-ui, -apple-system, sans-serif
- **Role:** Hero headlines, section titles, logo logotype pairing, product names, navigation labels, button text, and all display-level typography.
- **Characteristics:** Geometric sans-serif with clean circular letterforms, excellent readability at large sizes, and a warm yet professional feel that complements the sculpted brand symbol.

### 2. Body & UI Interface: **Inter**
- **Weights:** Regular (400), Medium (500), SemiBold (600)
- **Fallback:** Roboto, Helvetica Neue, Arial, sans-serif
- **Role:** Body text, long-form articles, metadata, UI controls, navigation, tables, form inputs, and product descriptions.
- **Characteristics:** Unrivaled micro-legibility at small sizes, tall x-height, extensive weight spectrum, and optimized for screen rendering.

### 3. Technical & Engineering Data: **JetBrains Mono**
- **Fallback:** Fira Code, SF Mono, Menlo, Consolas, monospace
- **Role:** CAD measurements, G-code snippets, dimensions (mm/inches), serial numbers, batch IDs, file sizes, and technical specifications.
- **Characteristics:** Clear distinction between 0 and O, 1 and l, tabular figures.

---

## 📐 Type Scale & Hierarchy

| Token | Size | Line Height | Weight | Font | Tracking | Typical Application |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `text-display` | 56px / 3.5rem | 1.1 | 700 (Bold) | Poppins | -0.03em | Landing page hero statements |
| `text-h1` | 40px / 2.5rem | 1.2 | 700 (Bold) | Poppins | -0.02em | Section titles, feature headers |
| `text-h2` | 32px / 2.0rem | 1.25 | 600 (SemiBold) | Poppins | -0.01em | Category titles, modal titles |
| `text-h3` | 24px / 1.5rem | 1.3 | 600 (SemiBold) | Poppins | 0.00em | Card headers, maker shop titles |
| `text-body-lg` | 18px / 1.125rem | 1.5 | 400 (Regular) | Inter | 0.00em | Intro paragraphs, callout text |
| `text-body` | 16px / 1.0rem | 1.5 | 400 (Regular) | Inter | 0.00em | Standard body copy, descriptions |
| `text-caption` | 14px / 0.875rem | 1.4 | 500 (Medium) | Inter | +0.01em | Form labels, helper text |
| `text-mono` | 13px / 0.8125rem | 1.4 | 500 (Medium) | JetBrains Mono | 0.00em | Specs (e.g., `PLA+ 0.16mm Layer`) |

---

## 🔠 Wordmark Typography

The **BUDE MADE** wordmark uses **Poppins Bold** with custom letter-spacing:
- **Letter Spacing:** `0.15em` (expanded for visual weight and authority)
- **Case:** ALL CAPS
- **Color (on dark):** `#FFFFFF`
- **Color (on light):** `#061D2E` (Midnight Navy)

The tagline *"Find it. Download it. Get it made."* uses:
- **Font:** Poppins Medium
- **Size:** Relative to wordmark height (~30% of wordmark font-size)
- **"Download it."** rendered in **Cobalt Blue** (`#1F4FE6`) for emphasis; all other words in Midnight Navy or White depending on background.
- **"Get it made."** rendered in **Electric Blue** (`#008DF1`) for emphasis.

---

## 💻 Web Font Integration

```html
<!-- Google Fonts Preconnect -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
```

```css
:root {
  --font-brand: 'Poppins', sans-serif;
  --font-body: 'Inter', sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
}
```

---

© 2026 Bude Global Enterprise. All rights reserved.
