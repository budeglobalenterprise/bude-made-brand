# BUDE MADE — Mobile App Concept Specification

Full mobile app wireframe and interaction specification, sourced from the official brand concept board (Section 07).

---

## 📱 App Overview

The BUDE MADE mobile app is a native marketplace experience optimized for makers, buyers, and fabricators. The design uses a dark-mode-first approach with the Midnight Navy (`#061D2E`) foundation.

---

## 🏠 Home Screen

### Header Zone
- **Avatar:** 40px circle, user profile photo, left-aligned
- **Greeting:** "Hello, [Name]" — Poppins SemiBold, 20pt, White
- **Subtitle:** "What are you looking for?" — Inter Regular, 14pt, `#64748B`
- **Action Icons:** Notification bell + Cart icon, right-aligned, 24px

### Search Bar
- **Style:** Full-width rounded rectangle, 48px height, 12px radius
- **Background:** `rgba(255, 255, 255, 0.08)` (glassmorphism)
- **Placeholder:** "Search products, models, designs..." — Inter Regular, 14pt, `#64748B`
- **Icon:** Search icon, 20px, `#64748B`

### Category Quick-Links
- **Layout:** 4 equally-spaced circular icons in a horizontal row
- **Icon Size:** 48px within a 64px touch target
- **Icon Background:** `rgba(0, 141, 241, 0.1)` (Electric Blue @ 10%)
- **Label:** Inter Medium, 12pt, White, centered below icon
- **Categories:**

| Icon | Label | Destination |
| :--- | :--- | :--- |
| 📦 | Physical | Physical products browse |
| 💻 | Digital | Digital downloads browse |
| 🛠️ | Custom | Custom Made / RFQ flow |
| 🚀 | Launch | Maker Launch campaigns |

### Recommended Products Section
- **Header:** "Recommended for you" — Poppins SemiBold, 18pt, White
- **Layout:** 2-column grid, equal-width product cards
- **Card Specs:**
  - Border-radius: 16px
  - Background: `rgba(30, 41, 59, 0.6)` (glassmorphism)
  - Product image: Full-width, 16px top radius
  - Product name: Poppins Medium, 14pt, White
  - Price: Poppins SemiBold, 16pt, Cyan `#00C9C8`
  - Heart icon: Top-right overlay, 24px

### Maker Launch Section
- **Header:** "Maker Launch" — Poppins SemiBold, 18pt, White
- **Card Style:** Full-width horizontal card
  - Product preview image: Left side, 120px
  - Title: Poppins SemiBold, 16pt, White
  - Interest count: "12 Interested" — Inter Regular, 14pt, `#64748B`
  - CTA: "I'm Interested" button — Electric Blue fill, white text, 8px radius

---

## 📂 Tab Bar

| Tab | Icon | Label | Active Color |
| :--- | :--- | :--- | :--- |
| 1 | 🏠 | Home | Electric Blue `#008DF1` |
| 2 | 🔍 | Search | White (inactive) → Electric Blue |
| 3 | 🛠️ | Custom | White (inactive) → Electric Blue |
| 4 | ❤️ | Saved | White (inactive) → Electric Blue |
| 5 | 👤 | Profile | White (inactive) → Electric Blue |

- **Tab Bar Height:** 64px + safe area
- **Background:** Midnight Navy `#061D2E` with top border `rgba(255, 255, 255, 0.08)`
- **Label Font:** Inter Medium, 10pt
- **Active Indicator:** Filled icon variant + Electric Blue color

---

## 🔔 App Icon Specification

### iOS
- **Master Size:** 1024×1024px
- **Shape:** Continuous corners (iOS standard)
- **Design:** 3D Hero Symbol centered on gradient background (Electric Blue → Midnight Navy)
- **Export Sizes:** 1024, 512, 256, 180, 167, 152, 120, 87, 80, 76, 60, 58, 40, 29, 20px

### Android
- **Adaptive Icon:** Foreground (symbol) + Background (gradient)
- **Foreground Safe Zone:** 66% of 108dp
- **Export Sizes:** xxxhdpi (192), xxhdpi (144), xhdpi (96), hdpi (72), mdpi (48)

### PWA
- **Sizes:** 512, 384, 256, 192, 128, 96, 72, 48px
- **Background Color:** `#061D2E`
- **Theme Color:** `#008DF1`

---

## 🚀 Splash Screen

### Dark Theme (Default)
- **Background:** Midnight Navy `#061D2E`
- **Content:** 3D Hero Symbol centered, ~200px, with subtle glow
- **Wordmark:** "BUDE MADE" below symbol, Poppins Bold, 24pt, White
- **Tagline:** "Find it. Download it. Get it made." — Poppins Medium, 12pt, `#64748B`

### Light Theme
- **Background:** Soft Background `#F7F9FC`
- **Content:** Flat Vector symbol, Midnight Navy
- **Wordmark:** Midnight Navy text

---

© 2026 Bude Global Enterprise. All rights reserved.
