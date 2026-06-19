# UI Component Specification v1.0

This document defines the standardized set of UI components used by the Doc2Web engine to transform structured data into a visual webpage. 

## 📐 Design Principles
- **Atomic Design**: Each component is a self-contained module with a specific purpose.
- **Data-Driven**: Components are rendered based on a strict JSON schema.
- **Responsive**: All components are built with Tailwind CSS to ensure mobile-first compatibility.

---

## 📦 Component Library

### 1. `hero_section`
- **Purpose**: Primary landing area for the page.
- **Properties**:
    - `title` (string): Main headline.
    - `subtitle` (string): Supporting descriptive text.
    - `cta_text` (string): Call-to-action button label.
    - `cta_link` (string): Destination URL.
    - `image_url` (string, optional): Background or side image.

### 2. `feature_grid`
- **Purpose**: Displaying core highlights or features in a grid format.
- **Properties**:
    - `title` (string): Section heading.
    - `subtitle` (string, optional): Section description.
    - `items` (array): 
        - `icon` (string): Icon identifier or Emoji.
        - `title` (string): Feature title.
        - `description` (string): Detailed description.

### 3. `content_split`
- **Purpose**: Detailed content presentation with alternating visuals.
- **Properties**:
    - `title` (string): Section heading.
    - `content` (string): Long-form descriptive text.
    - `image_url` (string): Visual asset URL.
    - `layout` (enum: `"left"`, `"right"`): Image positioning.

### 4. `pricing_table`
- **Purpose**: Displaying tiered options or plan comparisons.
- **Properties**:
    - `title` (string): Section heading.
    - `plans` (array):
        - `name` (string): Plan identifier.
        - `price` (string): Pricing information.
        - `features` (array): List of included attributes.
        - `is_highlighted` (boolean): Primary plan indicator.

### 5. `testimonial_slider`
- **Purpose**: Social proof and user testimonials.
- **Properties**:
    - `title` (string): Section heading.
    - `testimonials` (array):
        - `quote` (string): The testimonial text.
        - `author` (string): Person's name.
        - `role` (string): Title or company.
        - `avatar` (string): Profile image URL.

### 6. `faq_section`
- **Purpose**: Clarifying common questions via an interactive accordion.
- **Properties**:
    - `title` (string): Section heading.
    - `faqs` (array):
        - `question` (string): The query.
        - `answer` (string): The detailed response.

### 7. `cta_banner`
- **Purpose**: Final conversion point at the end of the page.
- **Properties**:
    - `title` (string): Bold closing headline.
    - `subtitle` (string): Supporting text.
    - `cta_text` (string): Button label.
    - `cta_link` (string): Destination URL.

### 8. `footer`
- **Purpose**: Copyright and site-map information.
- **Properties**:
    - `company_name` (string): Entity name.
    - `links` (array): `{ "label": "...", "url": "..." }`.
    - `copyright` (string): Copyright statement.
