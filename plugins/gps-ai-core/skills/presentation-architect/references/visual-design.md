# Visual Design Guidelines

For GPS-AI decks, the colours, slide types and 20pt body minimum in `gps-ai-document-style-system` ("PowerPoint colour system" and deck standards) win over the general palettes and sizes below, which are for client-branded or neutral decks.

## Chart Type Selection

Choose charts based on the relationship you're showing, not aesthetics.

### Comparison Charts

**Bar Chart** (Horizontal or Vertical)
- **Use for**: Comparing values across categories
- **Best when**: 3-12 categories, discrete data
- **Example**: "Revenue by product line" or "Customer satisfaction by region"
- **Direction**: Horizontal bars for long category names, vertical for time series

**Grouped/Clustered Bar Chart**
- **Use for**: Comparing multiple values across categories
- **Best when**: 2-4 series, up to 8 categories
- **Example**: "Q1 vs Q2 sales by product"
- **Caution**: More than 4 series becomes cluttered - consider alternatives

**Stacked Bar Chart**
- **Use for**: Showing part-to-whole relationships over categories
- **Best when**: Composition matters more than individual values
- **Example**: "Market share breakdown by competitor over 5 years"
- **Caution**: Hard to compare middle segments - only use when total matters most

**Column Chart**
- **Use for**: Time series comparisons with discrete periods
- **Best when**: Monthly, quarterly, or yearly data
- **Example**: "Monthly website traffic over 12 months"

### Trend Charts

**Line Chart**
- **Use for**: Showing trends over continuous time
- **Best when**: Many data points, continuous time series
- **Example**: "Stock price over 2 years" or "Daily active users over 6 months"
- **Guidelines**: Limit to 5 lines maximum, use distinct colors

**Area Chart**
- **Use for**: Showing trend with emphasis on magnitude
- **Best when**: Highlighting volume/accumulation
- **Example**: "Total cumulative sales over time"
- **Stacked Area**: Use for showing composition over time, but less precise than line

**Sparklines**
- **Use for**: Inline micro-trends
- **Best when**: Space is limited, general trend is more important than specific values
- **Example**: "Performance indicators in table cells"

### Relationship Charts

**Scatter Plot**
- **Use for**: Showing correlation between two variables
- **Best when**: Looking for patterns, clusters, or outliers
- **Example**: "Price vs customer satisfaction" or "Marketing spend vs revenue"
- **Add**: Trend line if correlation exists, size for third variable (bubble chart)

**Bubble Chart**
- **Use for**: Three-dimensional comparison (X, Y, and size)
- **Best when**: Showing complex relationships
- **Example**: "Market attractiveness (X) vs competitive position (Y) sized by revenue"
- **Caution**: Hard to read precisely - use for general positioning

### Distribution Charts

**Histogram**
- **Use for**: Showing frequency distribution
- **Best when**: Analyzing distribution patterns
- **Example**: "Number of customers by age range"

**Box Plot**
- **Use for**: Showing distribution statistics (median, quartiles, outliers)
- **Best when**: Comparing distributions across groups
- **Example**: "Salary ranges by department"

### Part-to-Whole Charts

**Pie Chart**
- **Use for**: Showing simple proportions of a whole
- **Best when**: 3-5 segments, one segment is dominant (>25%)
- **Example**: "Market share by top 4 players"
- **Avoid**: More than 5 slices, similar-sized segments, 3D effects
- **Alternative**: Use bar chart instead for better precision

**Donut Chart**
- **Use for**: Same as pie chart, with center available for label/value
- **When**: Slight preference over pie for modern aesthetic

**Treemap**
- **Use for**: Hierarchical part-to-whole with many categories
- **Best when**: Showing nested proportions
- **Example**: "Revenue by division → region → product"

### Flow/Process Charts

**Waterfall Chart**
- **Use for**: Showing cumulative effect of sequential values
- **Best when**: Breaking down from starting to ending value
- **Example**: "Bridge from last year's revenue ($100M) to this year ($120M)"

**Funnel Chart**
- **Use for**: Showing progressive reduction through stages
- **Best when**: Conversion processes
- **Example**: "Sales funnel: Leads → Qualified → Proposal → Closed"

**Sankey Diagram**
- **Use for**: Showing flow between multiple states
- **Best when**: Transfer between categories matters
- **Example**: "Customer journey from source to conversion"

### Matrix/Grid Charts

**Heatmap**
- **Use for**: Showing intensity across two dimensions
- **Best when**: Many intersecting categories
- **Example**: "Website engagement by day-of-week and hour"

**2x2 Matrix**
- **Use for**: Categorizing items on two dimensions
- **Best when**: Strategic positioning
- **Example**: "BCG Matrix: Market growth vs relative market share"

---

## Layout Principles

### The Grid System

Use consistent grid alignment for professional appearance:
- **Margins**: 1" on all sides minimum for PowerPoint (72 points)
- **Columns**: Divide slide into 2, 3, or 4 columns for content placement
- **Baseline Grid**: Align text baselines for visual harmony

### Whitespace (Negative Space)

Whitespace is a design element, not empty space:
- **Breathing room**: 20-30% of slide should be empty
- **Focus**: More whitespace = more importance
- **Chunking**: Use whitespace to group related items
- **Margins**: Generous margins prevent claustrophobia

### Visual Hierarchy

Guide the eye through intentional hierarchy:

**1. Size**: Larger = more important
- Headers: 32-44pt
- Subheaders: 24-28pt
- Body text: 18-24pt (never below 18pt)
- Captions: 14-16pt

**2. Weight**: Bolder = more important
- Titles: Bold or Semibold
- Body: Regular
- Annotations: Light

**3. Color**: Contrast = importance
- Primary message: High contrast (dark on light, light on dark)
- Supporting info: Medium contrast
- Background elements: Low contrast

**4. Position**: Top-left to bottom-right reading pattern
- Most important content in top-left quadrant
- Call-to-action in bottom-right

### Alignment

**Consistency is key**:
- Align all elements to grid
- Use consistent alignment (left, center, right) within sections
- Left-align body text for readability
- Center-align headlines only when intentional

**Rule of Odds**: Groups of 3 or 5 items feel more balanced than 2 or 4

### Proximity

**Gestalt Principle**: Elements close together are perceived as related
- Group related items with proximity (not boxes)
- Separate unrelated items with space
- Use proximity > color to show relationships

---

## Color Psychology and Palettes

### Color Meanings (Western Business Context)

**Blue**: Trust, stability, professionalism, calm
- Use for: Corporate presentations, financial services, healthcare
- Caution: Can feel cold or impersonal

**Green**: Growth, health, environment, prosperity
- Use for: Sustainability, finance (positive), nature/outdoor
- Caution: Avoid for technology (can seem dated)

**Red**: Urgency, passion, danger, importance
- Use for: Alerts, emphasis, energy, food/beverage
- Caution: Can induce stress, use sparingly

**Orange**: Creativity, enthusiasm, affordability
- Use for: Call-to-action, innovation, youth brands
- Caution: Can seem cheap if overused

**Purple**: Luxury, creativity, wisdom
- Use for: Premium products, education, spirituality
- Caution: Difficult to use at scale

**Yellow**: Optimism, clarity, caution
- Use for: Highlights, innovation, grab attention
- Caution: Hard to read, can strain eyes

**Gray**: Neutral, professional, balance
- Use for: Background, supporting elements
- Caution: Too much gray is depressing

### Professional Color Palettes

**Corporate/Conservative**:
- Primary: Navy Blue (#003366)
- Secondary: Light Gray (#E5E5E5)
- Accent: Gold/Orange (#F39C12)
- Use: Financial services, law, enterprise B2B

**Modern/Tech**:
- Primary: Electric Blue (#0066FF)
- Secondary: Dark Gray (#2C3E50)
- Accent: Bright Cyan (#00D9FF)
- Use: SaaS, startups, technology

**Trustworthy/Healthcare**:
- Primary: Teal (#008080)
- Secondary: Soft Gray (#F0F0F0)
- Accent: Warm Orange (#FF8C42)
- Use: Healthcare, education, non-profits

**Bold/Creative**:
- Primary: Deep Purple (#6C3483)
- Secondary: Charcoal (#34495E)
- Accent: Bright Magenta (#E91E63)
- Use: Agencies, creative services, entertainment

### Color Application Rules

**60-30-10 Rule**:
- 60% primary (usually neutral - backgrounds)
- 30% secondary (brand color - headers, graphics)
- 10% accent (call-to-action, emphasis)

**Accessibility**:
- Minimum contrast ratio: 4.5:1 for text
- Test with WebAIM contrast checker
- Use patterns + color (not just color) for colorblind accessibility

**Data Visualization Colors**:
- **Sequential**: Use for ordered data (light to dark of same hue)
- **Diverging**: Use for data with meaningful midpoint (e.g., red-white-blue for profit/loss)
- **Categorical**: Use distinct hues for unrelated categories (avoid red/green together)

---

## Typography

### Font Selection

**Serif Fonts** (Traditional, Formal)
- Use for: Long-form reading, traditional industries
- Examples: Georgia, Garamond, Times New Roman
- Caution: Can feel dated in some contexts

**Sans-Serif Fonts** (Modern, Clean)
- Use for: Presentations, digital content, contemporary brands
- Examples: Helvetica, Arial, Calibri, Open Sans
- Preferred for most business presentations

**Monospace Fonts** (Technical)
- Use for: Code, data, technical specifications
- Examples: Courier, Consolas, Monaco

### Font Pairing

**Use maximum 2 font families per presentation**:
- Headlines: One font (can be distinctive)
- Body: Another font (must be highly readable)

**Proven Pairs**:
- Montserrat (bold headlines) + Open Sans (body)
- Playfair Display (serif headlines) + Source Sans Pro (sans body)
- Roboto (headlines) + Roboto (body, different weights)

### Readability Standards

**Minimum Sizes**:
- Headlines: 32pt minimum
- Body text: 18pt minimum (24pt preferred)
- Captions: 14pt minimum (16pt preferred)
- Never below 14pt for any text

**Line Length**: 45-75 characters per line for optimal readability

**Line Spacing (Leading)**: 120-150% of font size
- 24pt font → 29-36pt line spacing

**Letter Spacing (Tracking)**:
- Headlines in ALL CAPS: +5-10% tracking
- Body text: 0% tracking (default)

### Emphasis Techniques

**Hierarchy through typography**:
1. Size (most effective)
2. Weight (bold vs regular)
3. Color (high contrast vs medium contrast)
4. Style (italic for quotes/emphasis only)

**Avoid**:
- ALL CAPS for more than 3-4 words
- Underline (reserve for hyperlinks)
- More than one emphasis technique at once

---

## Slide Layout Patterns

### Title Slide
- Large title (44-60pt)
- Subtitle/date (24-28pt)
- Speaker/company (18-20pt)
- Minimal graphics (logo, brand element)
- Generous whitespace (60%+)

### Content Slide (Text-Heavy)
- Header aligned left or center (32-36pt)
- 3-6 bullet points maximum (20-24pt)
- Sub-bullets only if essential (18-20pt)
- Supporting image if relevant (right side, 40-50% width)
- Whitespace: 20-30%

### Chart/Data Slide
- Header as takeaway/insight, not title (32-36pt)
- Chart takes 60-70% of slide
- Clear axis labels (16-18pt)
- Data labels on chart itself (14-16pt)
- Source citation (12-14pt, bottom-right)
- Whitespace: 15-20%

### Image Slide
- Full-bleed image or large centered image
- Text overlay (if needed): high contrast, 36-44pt
- Minimal text (one key message)
- Whitespace: Negative space in image

### Quote Slide
- Large quote text (28-36pt)
- Attribution (18-20pt)
- Background image or simple solid color
- Use pull quotes only for powerful statements

### Comparison Slide (2-Column)
- Header (32-36pt)
- Equal width columns
- Parallel structure in each column
- Visual separator (subtle line or whitespace)
- Balance content between columns

### Process/Timeline Slide
- Horizontal flow (left to right)
- 3-5 steps maximum
- Icons or numbers for each step
- Brief description under each (16-18pt)
- Arrows or connectors between steps
