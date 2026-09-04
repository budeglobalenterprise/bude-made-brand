# BUDE MADE — Homepage Concept Specification

Full wireframe and design specification for the BUDE MADE marketplace homepage, sourced from the official brand concept board (Section 06).

---

## 📐 Page Structure

```text
┌────────────────────────────────────────────────────────────────────┐
│ NAVIGATION BAR                                                     │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  HERO SECTION                                                      │
│  ┌─────────────────────────────┬──────────────────────────────┐   │
│  │ Find it.                    │                              │   │
│  │ Download it.                │    [3D Hero Symbol]          │   │
│  │ Get it made.                │    floating with depth       │   │
│  │                             │                              │   │
│  │ Discover products and       │                              │   │
│  │ digital designs from        │                              │   │
│  │ independent creators...     │                              │   │
│  │                             │                              │   │
│  │ [Explore] [Get Something Made]                             │   │
│  └─────────────────────────────┴──────────────────────────────┘   │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  CATEGORY CARDS                                                    │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐            │
│  │ Physical │ │ Digital  │ │ Custom   │ │ Maker    │            │
│  │ Products │ │Downloads │ │ Made     │ │ Launch   │            │
│  │          │ │          │ │          │ │          │            │
│  │ Tangible │ │ STL, 3D  │ │ Tell     │ │ Back     │            │
│  │ goods... │ │ models...│ │ makers...│ │ ideas... │            │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘            │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  FEATURED MAKERS                                    [View all →]  │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐    │
│  │ [Avatar]   │ │ [Avatar]   │ │ [Avatar]   │ │ [Avatar]   │    │
│  │ Aarthi     │ │ LogoKnots  │ │ Honey      │ │ ProtoWorks │    │
│  │ Studio     │ │            │ │ Trails     │ │            │    │
│  │ 3D Print   │ │ Crochet &  │ │ Raw Honey  │ │ Engineering│    │
│  │            │ │ Knit       │ │ Collection │ │ Prototyping│    │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘    │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│ FOOTER                                                             │
└────────────────────────────────────────────────────────────────────┘
```

---

## 🧩 Component Specifications

### Navigation Bar
- **Height:** 64px
- **Background:** White `#FFFFFF` with subtle bottom border `#E2E8F0`
- **Logo:** BUDE MADE symbol + wordmark, 32px height
- **Links:** `Explore` | `Digital` | `Custom Made` | `Maker Launch` | `Makers`
  - Font: Poppins Medium, 14pt, Midnight Navy `#061D2E`
  - Active state: Electric Blue `#008DF1` with 2px bottom border
- **Search:** Expandable icon → search field, "Search anything..." placeholder
- **Sign In:** Poppins Medium, 14pt
- **Become a Maker:** CTA button, Bude Flow gradient, white text, 12px/24px padding, 8px border-radius

### Hero Section
- **Height:** ~600px (responsive)
- **Background:** Soft Background `#F7F9FC`
- **Left Column (Text):**
  - Headline: Poppins Bold, 56pt, Midnight Navy `#061D2E`
  - "Download it." colored Cobalt Blue `#1F4FE6`
  - "Get it made." colored Electric Blue `#008DF1`
  - Subtext: Inter Regular, 18pt, `#64748B`
  - Buttons:
    - `Explore` — Outlined, 1px Midnight Navy border, 12px/24px padding
    - `Get Something Made` — Bude Flow gradient fill, white text
- **Right Column (Visual):**
  - 3D Hero Mark, ~400px height, floating with subtle shadow/glow

### Category Cards
- **Layout:** 4-column grid, equal width
- **Card Style:**
  - Background: White `#FFFFFF`
  - Border: 1px `#E2E8F0`
  - Border-radius: 12px
  - Padding: 24px
  - Icon: 32px, Electric Blue `#008DF1`
  - Title: Poppins SemiBold, 18pt, Midnight Navy
  - Description: Inter Regular, 14pt, `#64748B`
  - Hover: Subtle shadow elevation + border color transitions to Electric Blue

### Featured Makers
- **Layout:** Horizontal scroll (mobile) or 4-column grid (desktop)
- **Card Style:**
  - Avatar: 64px circle, border 2px Electric Blue
  - Name: Poppins SemiBold, 16pt
  - Specialization: Inter Regular, 14pt, `#64748B`
  - Hover: Card lifts with shadow

---

## 🎨 Design Tokens

```css
/* Homepage-specific tokens */
--hero-bg: #F7F9FC;
--hero-headline-size: 3.5rem;
--card-radius: 12px;
--card-border: 1px solid #E2E8F0;
--card-padding: 24px;
--nav-height: 64px;
--cta-radius: 8px;
```

---

© 2026 Bude Global Enterprise. All rights reserved.
