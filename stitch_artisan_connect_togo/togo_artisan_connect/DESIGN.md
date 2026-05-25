---
name: Togo Artisan Connect
colors:
  surface: '#f7f9ff'
  surface-dim: '#c9dcf3'
  surface-bright: '#f7f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#edf4ff'
  surface-container: '#e3efff'
  surface-container-high: '#d9eaff'
  surface-container-highest: '#d1e4fb'
  on-surface: '#091d2e'
  on-surface-variant: '#41474e'
  inverse-surface: '#203243'
  inverse-on-surface: '#e8f2ff'
  outline: '#72787f'
  outline-variant: '#c1c7cf'
  surface-tint: '#2f6388'
  primary: '#003b5a'
  on-primary: '#ffffff'
  primary-container: '#1a5276'
  on-primary-container: '#94c5ee'
  inverse-primary: '#9bccf6'
  secondary: '#006397'
  on-secondary: '#ffffff'
  secondary-container: '#71c0fe'
  on-secondary-container: '#004d77'
  tertiary: '#705d00'
  on-tertiary: '#ffffff'
  tertiary-container: '#caa911'
  on-tertiary-container: '#4c3e00'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#cbe6ff'
  primary-fixed-dim: '#9bccf6'
  on-primary-fixed: '#001e30'
  on-primary-fixed-variant: '#0e4b6e'
  secondary-fixed: '#cce5ff'
  secondary-fixed-dim: '#92ccff'
  on-secondary-fixed: '#001d31'
  on-secondary-fixed-variant: '#004b73'
  tertiary-fixed: '#ffe174'
  tertiary-fixed-dim: '#e7c433'
  on-tertiary-fixed: '#221b00'
  on-tertiary-fixed-variant: '#554500'
  background: '#f7f9ff'
  on-background: '#091d2e'
  surface-variant: '#d1e4fb'
typography:
  headline-xl:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 22px
    fontWeight: '700'
    lineHeight: 28px
  body-lg:
    fontFamily: Atkinson Hyperlegible Next
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Atkinson Hyperlegible Next
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-lg:
    fontFamily: Atkinson Hyperlegible Next
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-md:
    fontFamily: Atkinson Hyperlegible Next
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  touch-target: 48px
  margin-mobile: 1.25rem
  gutter-mobile: 1rem
  stack-sm: 0.5rem
  stack-md: 1rem
  stack-lg: 2rem
---

## Brand & Style

This design system is built to bridge the gap between traditional craftsmanship and modern digital commerce in Togo. The brand personality is **reliable, communal, and empowering**. It balances a professional "marketplace" feel with a warm, local accessibility that respects the user's cultural context.

The visual style is **Corporate / Modern** with a heavy emphasis on **High-Contrast accessibility**. We prioritize clarity over decoration to ensure users with varying levels of tech literacy can navigate with confidence. The aesthetic avoids unnecessary visual noise, using whitespace and structural alignment to create a "safe" digital environment for financial transactions and service bookings.

Key emotional responses:
- **Trust:** Solid colors and structured layouts reassure users of the platform's legitimacy.
- **Ease:** Large interaction zones and clear paths minimize cognitive load.
- **Pride:** High-quality typography elevates the artisan's work to a professional standard.

## Colors

The palette is anchored in a professional "Deep Blue" to establish authority and trust, supported by a "Bright Blue" for primary actions and energetic highlights. 

- **Primary (#1A5276):** Used for navigation bars, primary buttons, and critical branding elements.
- **Secondary (#2E86C1):** Used for secondary actions, active states, and informative icons.
- **Tertiary (#F4D03F):** A vibrant yellow-gold used sparingly for "Artisan Verified" badges or star ratings, providing a warm, local contrast.
- **Neutral (#2C3E50):** A deep charcoal for text and icons to ensure maximum legibility against white backgrounds.
- **Backgrounds:** Stick to a pure white (#FFFFFF) or very light grey (#F8F9F9) to maintain high contrast and a clean canvas for product photography.

## Typography

Typography is the primary tool for accessibility in this design system. We use **Plus Jakarta Sans** for headings to provide a friendly, modern, and professional look. For all body text and UI labels, we use **Atkinson Hyperlegible Next**, specifically designed to increase character recognition and improve legibility for users with low vision or lower literacy levels.

- **Scale:** Body text never drops below 16px to ensure readability on various mobile screen qualities.
- **Hierarchy:** Headlines use a bold weight to clearly demarcate sections of the app. 
- **Readability:** Line heights are generous (1.5x for body) to prevent lines of text from crowding each other.

## Layout & Spacing

The layout follows a **fluid grid** model optimized for mobile-first interaction. We utilize a strict 8px spacing scale to maintain rhythm and predictability.

- **Margins:** A consistent 20px (1.25rem) side margin ensures content does not feel cramped on small devices.
- **Touch Targets:** A minimum 48x48px area is enforced for all interactive elements (buttons, links, toggles) to accommodate all hand sizes and dexterity levels.
- **Vertical Rhythm:** Content is organized in "stacks." Use 16px (stack-md) for related items and 32px (stack-lg) to separate distinct functional blocks.
- **Grid:** Use a 4-column layout for mobile. Elements should snap to these columns to maintain vertical alignment and visual order.

## Elevation & Depth

To maintain clarity and accessibility, the design system uses **Tonal Layers** and **Low-contrast outlines** rather than heavy shadows.

- **Surface Levels:** The base background is white. Secondary containers (like artisan cards or input groups) use a subtle light grey (#F2F4F4) to differentiate themselves.
- **Borders:** Use 1px solid borders in a light neutral tone (#D5DBDB) for card boundaries and input fields. Avoid shadows for depth; instead, use a slightly darker border or a subtle color fill to indicate "elevation."
- **Focus States:** When an element is focused or active, use a 2px stroke of the Primary Color (#1A5276) to provide an unambiguous visual cue.

## Shapes

Shapes in the design system are **Rounded**, conveying a sense of approachability and modern friendliness.

- **Components:** Standard buttons, input fields, and cards use a 0.5rem (8px) corner radius.
- **Large Elements:** Larger containers or image carousels use `rounded-lg` (1rem / 16px) to soften the overall UI.
- **Icons:** Icons should be contained within a rounded-square or circular container when used as primary navigation triggers to increase their visual weight.

## Components

### Buttons
- **Primary:** Solid Deep Blue background with white Atkinson Hyperlegible text. Full-width on mobile for easy thumb reach.
- **Secondary:** Outlined Bright Blue with 2px stroke. Used for non-critical actions like "View Gallery."

### Input Fields
- Labels must always be visible (no floating labels that disappear).
- Use large, clear helper text below the field for instructions (e.g., "Enter your phone number starting with 90").
- Minimum height of 56px for the input box to ensure a large touch target.

### Artisan Cards
- Features a large profile/work photo (top), a clear title (Plus Jakarta Sans), and a "Verified" badge using the Tertiary yellow.
- Use a light grey border to define the card area.

### Chips/Tags
- Used for service categories (e.g., "Carpentry", "Tailoring").
- Use a light blue tint background with Deep Blue text. 
- Ensure a minimum height of 32px for interactivity.

### Lists
- Use generous padding (16px) between list items.
- Every list item should have a chevron icon or a clear arrow to indicate it is tappable.

### Navigation
- A bottom navigation bar with clearly labeled icons. Labels are mandatory, as icons alone can be ambiguous.
- Active states use the Primary Blue for both the icon and the label.