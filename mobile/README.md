# Mobile Application Brand Assets

Specifications for native iOS, Android, and Web Progressive Web App (PWA) builds. All concepts are sourced from the official brand concept board (Section 07).

---

## 📱 App Concept Overview

The BUDE MADE mobile app provides a personalized marketplace experience with focus on discovery, digital downloads, custom fabrication, and maker launches.

### Key Features
- **Personalized Greeting:** "Hello, [Name]" with contextual subtitle ("What are you looking for?")
- **Search Bar:** Persistent, prominent search ("Search products, models, designs...")
- **Category Quick-Links:** 4 circular category icons for rapid navigation
- **Recommended Products:** Personalized product card feed
- **Maker Launch Cards:** In-feed launch campaign cards with interest indicators

---

## 🧭 Navigation Structure

### Top Bar
```text
[Avatar] Hello, Aravind ▾          [🔔] [🛒]
         What are you looking for?
```

### Search Bar
```text
┌──────────────────────────────────────┐
│ 🔍 Search products, models, designs...│
└──────────────────────────────────────┘
```

### Category Quick-Links (Horizontal Row)
```text
  [📦]        [💻]        [🛠️]        [🚀]
Physical    Digital     Custom      Launch
```

### Bottom Tab Bar
```text
[🏠 Home] [🔍 Search] [🛠️ Custom] [❤️ Saved] [👤 Profile]
```

---

## 📋 Screen Specifications

### Home Screen
```text
┌────────────────────────────────────┐
│ [👤] Hello, Aravind               │
│      What are you looking for?     │
│                                    │
│ ┌──────────────────────────────┐  │
│ │ 🔍 Search products, models...│  │
│ └──────────────────────────────┘  │
│                                    │
│  (📦)    (💻)    (🛠️)    (🚀)     │
│ Physical Digital Custom  Launch    │
│                                    │
│ ─── Recommended for you ───────── │
│                                    │
│ ┌──────────┐ ┌──────────┐        │
│ │ [Photo]  │ │ [Photo]  │        │
│ │ Drone    │ │ Wall     │        │
│ │ Frame    │ │ Planter  │        │
│ │ $12,499  │ │ $2,499   │        │
│ └──────────┘ └──────────┘        │
│                                    │
│ ─── Maker Launch ─────────────── │
│                                    │
│ ┌──────────────────────────────┐  │
│ │ Smart Watering System        │  │
│ │ 12 Interested                │  │
│ │ [I'm Interested]             │  │
│ └──────────────────────────────┘  │
│                                    │
│ [🏠] [🔍] [🛠️] [❤️] [👤]         │
└────────────────────────────────────┘
```

---

## 🎨 Mobile Design Tokens

```css
/* Mobile-specific tokens */
--mobile-nav-height: 56px;
--mobile-tab-height: 64px;
--mobile-card-radius: 16px;
--mobile-avatar-size: 40px;
--mobile-category-icon-size: 48px;
--mobile-search-height: 48px;
--mobile-padding: 16px;

/* Colors (dark theme default) */
--mobile-bg: #4169E1;
--mobile-surface: rgba(30, 41, 59, 0.6);
--mobile-text-primary: #FFFFFF;
--mobile-text-secondary: #64748B;
--mobile-accent: #008DF1;
```

---

## 📁 Directories

- `app-icon/` — App store icon masters (1024×1024) and mipmap exports for iOS (AppIcon.appiconset) and Android (res/mipmap-*).
- `splash-screen/` — Launch screen assets for light and dark operating system themes.
- `ui-concepts/` — High-fidelity mobile screen mockups and interaction patterns.
