# SEO Guidelines for GPS-AI Thought Leadership

This document provides SEO optimisation guidance for GPS-AI thought leadership content to maximise search visibility and organic traffic.

## Contents
- SEO element generation (keywords, meta description, titles, headers, featured snippets)
- AI search (answer-first structure for ChatGPT, Google AI answers and similar tools)
- Internal linking, content length, technical checklist, keyword research, URL slugs

## SEO Element Generation

### Primary Keyword Selection

**Criteria for primary keywords**:
- 2-3 word phrase reflecting search intent
- Monthly search volume of 100-10,000 (sweet spot for SME/mid-market focus)
- Achievable competition level (avoid ultra-competitive enterprise terms)
- Direct alignment with pillar focus
- Natural fit for GPS-AI expertise positioning

**By Pillar - Suggested Primary Keywords**:

| Pillar | Primary Keyword Options |
|--------|------------------------|
| Governance-First AI | AI governance framework, AI risk management, AI policy template, ISO 42001 AI, responsible AI adoption |
| Mid-Market AI Reality | AI for mid-market, SME AI strategy, AI implementation budget, small business AI, affordable AI adoption |
| Psychology of AI Adoption | AI change management, AI workforce readiness, AI training programme, AI adoption resistance, AI literacy |
| Role-Specific AI Impact | AI workforce impact, AI job transformation, AI task analysis, AI augmentation, human AI collaboration |
| AI Myths Debunked | AI myths, AI hype reality, AI misconceptions, AI expectations, AI truth |

### Secondary Keywords

Generate 3-5 secondary keywords that:
- Support primary keyword theme
- Capture long-tail search variations
- Address related subtopics
- Enable internal linking opportunities

**Example Set (Primary: "AI governance framework")**:
- AI policy development
- AI risk assessment
- AI compliance requirements
- AI council charter
- AI decision rights

### Meta Description

**Requirements**:
- 155-160 characters (strict limit)
- Include primary keyword naturally
- Compelling value proposition
- Action-oriented language
- GPS-AI differentiator where possible

**Formula**:
`[Hook/Problem] + [Solution hint] + [GPS-AI angle] + [Implicit CTA]`

**Examples**:

✅ Good: "Most AI pilots fail not from tech issues but organisational readiness. Learn the 3 steps that separate successful AI adoption from expensive experiments." (158 chars)

✅ Good: "AI governance that enables rather than blocks. Practical ISO 42001-aligned frameworks designed for mid-market organisations without enterprise complexity." (156 chars)

❌ Bad: "GPS-AI helps organisations with AI transformation through governance and change management services for mid-market businesses." (Too generic, no hook)

### Title Options

Generate 3 title variants for each piece:

1. **Curiosity-Driven**: Creates knowledge gap or intrigue
   - "Why AI Pilots Stall (And the 3 Steps That Actually Matter)"
   - "The AI Myth That's Costing Mid-Market Organisations Millions"

2. **Benefit-Focused**: Clear outcome statement
   - "How to Build AI Governance That Accelerates Adoption"
   - "5 Steps to AI Literacy That Actually Sticks"

3. **Contrarian**: Challenges conventional wisdom
   - "Stop Chasing AI Innovation - Start Solving AI Problems"
   - "Why Your AI Strategy Shouldn't Look Like Enterprise AI Strategy"

**Title Optimisation Rules**:
- Include primary keyword in title (ideally first 60 characters)
- Keep under 60 characters for full SERP display
- Use numbers (odd numbers preferred: 3, 5, 7)
- Strong active verbs
- Avoid clickbait without substance

### Header Structure (H1, H2, H3)

**H1 (Article Title)**:
- One per article
- Include primary keyword
- Match meta title or be slight variation

**H2 (Major Sections)**:
- 4-7 per article
- Include primary or secondary keywords where natural
- Follow WHY-WHAT-HOW-NEXT structure
- Front-load important keywords

**H3 (Subsections)**:
- Use within H2 sections as needed
- Support detailed framework explanations
- Create scannable content structure
- Can include long-tail keywords

**Example Structure**:
```
H1: How to Build AI Governance That Actually Enables Adoption
  H2: Why Most AI Governance Fails
    H3: The Blocker Problem
    H3: The Missing Link: Enablement
  H2: What Governance-First AI Looks Like
    H3: Core Components
    H3: The GPS-AI Approach
  H2: How to Implement Effective AI Governance
    H3: Step 1: Establish Decision Rights
    H3: Step 2: Design Review Standards
    H3: Step 3: Build the AI Council
  H2: Next Steps: Your AI Governance Roadmap
```

### Featured Snippet Optimisation

Structure content to capture featured snippets:

**Definition Snippets**: Answer "what is X" questions clearly
```
**What is an AI Council?**
An AI Council is a cross-functional governance body responsible for oversight, risk management, and strategic direction of organisational AI adoption. Typically comprising 5-7 members from IT, legal, operations, and executive leadership, the AI Council establishes policies, approves high-risk use cases, and ensures AI initiatives align with business strategy.
```

**List Snippets**: Use numbered lists for "how to" content
```
**Five Steps to AI Governance:**
1. Establish decision rights and accountability
2. Define risk tiers and approval workflows
3. Create review standards (5-Point Human Check)
4. Build the AI Council structure
5. Implement monitoring and continuous improvement
```

**Table Snippets**: Use tables for comparisons
```
| Risk Tier | Examples | Approval Required |
|-----------|----------|-------------------|
| Low | Internal productivity tools | Team lead |
| Medium | Customer-facing content | Department head |
| High | Financial/legal decisions | AI Council |
```

## AI Search (Generative Engine and Answer Engine Optimisation)

Readers increasingly meet GPS-AI content as a summary written by ChatGPT, Google's AI answers, Perplexity or Copilot, not as a blue link. These tools quote pages that answer a question quickly, name their sources and are clearly written by someone accountable. Add the following to every article that will be published on GPS-AI's own site. For a third-party publication, apply the first three points only, since the publisher controls the rest.

1. **Answer first.** Under each question-style H2, open with a self-contained answer of 40-60 words, then expand. The paragraph must make sense if quoted alone, with the subject named rather than "it" or "this".
2. **Question headings.** Phrase at least three H2s as the questions a CFO, general manager or director would type ("What does an AI Council actually do?"). Keep them honest: the heading is the question and the paragraph beneath answers it.
3. **Dated, sourced facts.** Every statistic carries its source name and year in the sentence ("According to [source] ([year])..."). Unsourced figures are cut; `gps-ai-content-verifier` confirms the rest. Add a "Last updated: [date]" line and refresh it when the article is revised.
4. **FAQ block.** End with three to five questions and 40-60 word answers that add something the body did not. Three or five, not four.
5. **Author block.** Name, role and credentials in the form set by `gps-ai-contact-and-cta-standards` (Summary "About Andrew Cooke" form for the blog). Do not retype the bio here.
6. **Schema.** When the page is built as HTML, hand back JSON-LD for `Article` (author, datePublished, dateModified) and, if there is an FAQ block, `FAQPage`. Hand it back as a code block for whoever publishes the page; do not claim it has been installed.
7. **Plain page.** Key content sits in the page text, not only in images, tabs or PDFs, so retrieval tools can read it.

Hand back, with the SEO metadata: the question-style H2 list, the FAQ block, and the JSON-LD where relevant.

For a wider technical audit of the live site, point Andrew to the `small-business:seo-ai-visibility` or `marketing:seo-audit` plugin skills if they are available in his session; this skill covers how the article itself is written, not site-level fixes.

## Internal Linking Strategy

### Cross-Pillar Links

Create links between pillars to build topical authority:

| From Pillar | Link to Pillar | Anchor Text Example |
|-------------|----------------|---------------------|
| Governance-First | Psychology | "change management for AI governance" |
| Mid-Market | Governance | "right-sizing AI governance for SMEs" |
| Psychology | Role Impact | "addressing role change fears" |
| Myths Debunked | All pillars | Link to specific framework articles |

### Link Placement

- Include 3-5 internal links per article
- Distribute links throughout body (not clustered)
- Use descriptive anchor text (avoid "click here")
- Link to pillar cornerstone content
- Support reader journey to deeper engagement

## Content Length Guidelines

**By Content Type**:

| Content Type | Word Count | SEO Rationale |
|--------------|------------|---------------|
| Blog post | 1,200-2,000 | Balance depth with engagement |
| In-depth guide | 2,500-4,000 | Comprehensive pillar content |
| Quick tip | 500-800 | Social distribution focus |
| Conference content | 2,000-3,000 | Comprehensive but speakable |

**Long-form benefits**:
- Higher ranking potential for competitive keywords
- More internal linking opportunities
- Better featured snippet capture
- Stronger topical authority signals

## Technical SEO Checklist

For each piece, ensure:
- [ ] Primary keyword in title (first 60 chars)
- [ ] Primary keyword in meta description
- [ ] Primary keyword in H1
- [ ] Keywords in at least 2 H2 headers
- [ ] Keywords in first 100 words
- [ ] Alt text for any images
- [ ] 3-5 internal links with descriptive anchors
- [ ] External links to authoritative sources (1-2 max)
- [ ] Mobile-friendly formatting
- [ ] Readable URL slug (include primary keyword)

## Keyword Research Process

When generating SEO elements for new content:

1. **Identify pillar alignment** → Determines keyword family
2. **Check competitor content** → What keywords are they targeting?
3. **Validate search intent** → Does content match what searchers want?
4. **Select primary keyword** → Best balance of volume, competition, relevance
5. **Generate secondary keywords** → Supporting long-tail terms
6. **Create meta elements** → Title, description, headers
7. **Plan internal links** → Connect to pillar ecosystem

## URL Slug Guidelines

Format: `/blog/[primary-keyword-phrase]/`

**Examples**:
- `/blog/ai-governance-framework-mid-market/`
- `/blog/why-ai-pilots-fail/`
- `/blog/ai-change-management-guide/`

**Rules**:
- Include primary keyword
- Use hyphens (not underscores)
- Keep under 60 characters
- Avoid dates (unless time-sensitive)
- Lowercase only
