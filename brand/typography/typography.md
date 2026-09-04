# BUDE MADE — Typography System

Typography in BUDE MADE communicates engineering rigor, modernist geometric clarity, and high-readability across web, mobile, and print.

---

## 🔤 Type Families

### 1. Primary Display & Brand Header: **Plus Jakarta Sans** / **Outfit**
- **Fallback:** Montserrat, Inter, system-ui, -apple-system, sans-serif
- **Role:** Hero headlines, section titles, logo logotype pairing, product names.
- **Characteristics:** Wide geometric apertures, contemporary stance, modern industrial edge.

### 2. Body & UI Interface: **Inter**
- **Fallback:** Roboto, Helvetica Neue, Arial, sans-serif
- **Role:** Body text, long-form articles, metadata, UI controls, navigation, tables.
- **Characteristics:** Unrivaled micro-legibility at small sizes, tall x-height, extensive weight spectrum.

### 3. Technical & Engineering Data: **JetBrains Mono**
- **Fallback:** Fira Code, SF Mono, Menlo, Consolas, monospace
- **Role:** CAD measurements, G-code snippets, dimensions (mm/inches), serial numbers, batch IDs.
- **Characteristics:** Clear distinction between 0 and O, 1 and l, tabular figures.

---

## 📐 Type Scale & Hierarchy

| Token | Size | Line Height | Weight | Tracking | Typical Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `text-display` | 56px / 3.5rem | 1.1 | 800 (Bold) | -0.03em | Landing page hero statements |
| `text-h1` | 40px / 2.5rem | 1.2 | 700 (Bold) | -0.02em | Section titles, feature headers |
| `text-h2` | 32px / 2.0rem | 1.25 | 600 (SemiBold) | -0.01em | Category titles, modal titles |
| `text-h3` | 24px / 1.5rem | 1.3 | 600 (SemiBold) | 0.00em | Card headers, maker shop titles |
| `text-body-lg` | 18px / 1.125rem | 1.5 | 400 (Regular) | 0.00em | Intro paragraphs, callout text |
| `text-body` | 16px / 1.0rem | 1.5 | 400 (Regular) | 0.00em | Standard body copy, descriptions |
| `text-caption` | 14px / 0.875rem | 1.4 | 500 (Medium) | +0.01em | Form labels, helper text |
| `text-mono` | 13px / 0.8125rem | 1.4 | 500 (Medium) | 0.00em | Specs (e.g., `PLA+ 0.16mm Layer`) |

---

## 💻 Web Font Integration

```html
<!-- Google Fonts Preconnect -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
```

```css
:root {
  --font-brand: 'Plus Jakarta Sans', sans-serif;
  --font-body: 'Inter', sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
}
```

---

© 2026 Bude Global Enterprise. All rights reserved.
