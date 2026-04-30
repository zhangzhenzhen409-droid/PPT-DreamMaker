"""Built-in outline templates."""

from __future__ import annotations

TEMPLATES: dict[str, str] = {}


def _register(name: str, description: str, content: str):
    TEMPLATES[name] = content
    return content


# --- Generic Presentation ---
_register("generic", "Generic business presentation (cover + content + summary)", """\
---
title: "My Presentation"
author: "Author Name"
date: "2026"
theme: memphis
---

## Slide 1: Cover
> layout: cover
> subtitle: Your Subtitle Here
> accent: electric_blue
Author Name  |  2026

## Slide 2: Overview
> layout: content
> section_tag: Overview
> accent: electric_blue
Core message or hook for the audience.

## Slide 3: Topic One
> layout: content
> section_tag: Main Content
> accent: hot_pink

### Key Points
- Point one
- Point two
- Point three

### Steps
1. First step
2. Second step
3. Third step

## Slide 4: Data & Results
> layout: case_study
> section_tag: Results
> accent: electric_blue

### Pain Points
- Problem description
- Challenge context

### Approach
1. What we did
2. How we did it

### Key Insight
"Your key takeaway here."

### Metrics
- Metric One: 85%
- Metric Two: 2x

## Slide 5: Summary
> layout: summary
> accent: hot_pink
Summary title here

### Key Takeaways
- Takeaway one
- Takeaway two
- Takeaway three

## Slide 6: Q&A
> layout: qna
> subtitle: Thanks for listening!
> accent: electric_blue
""")


# --- Tech Sharing (matches existing content structure) ---
_register("tech_sharing", "Tech talk / knowledge sharing (4 cases + knowledge base)", """\
---
title: "Tech Sharing"
author: "Speaker Name"
date: "2026"
theme: memphis
---

## Slide 1: Cover
> layout: cover
> subtitle: From Automation to Value Thinking
> accent: hot_pink
Speaker Name  |  2026

## Slide 2: Overview
> layout: content
> section_tag: Case Studies
> accent: electric_blue
I delegate all repetitive tasks to AI.

### Cases
- Case 1: Project Proposal - 3 days to half day
- Case 2: Software Copyright - 1 week to 2 days
- Case 3: Social Media Automation - Fully automated
- Case 4: Product Demo - From scheduling to 10 minutes

## Slide 3: Case Study 1
> layout: case_study
> section_tag: Case 1
> subtitle: Project proposal details
> accent: hot_pink

### Pain Points
- Fixed format, repetitive content
- Reorganize technical roadmap every time

### Approach
1. Organize templates into structured prompts
2. Input project name + key technical points
3. AI generates draft, human reviews

### Key Insight
"Human provides the skeleton, AI fills in the details."

### Metrics
- Coverage: ≥ 85%
- Adoption: ≥ 70%
- Patents: 1

## Slide 4: Case Study 2
> layout: case_study
> section_tag: Case 2
> subtitle: Software copyright details
> accent: electric_blue

### Pain Points
- 60 pages of source code + manual
- 27+ features with screenshots
- Strict format, takes 1 week

### Approach
1. AI extracts feature list
2. Python script batch screenshots
3. Auto layout across 5 modules

### Key Insight
"If you've done something twice, automate it."

### Metrics
- Accuracy: ≥ 95%
- Speed: 60-100x
- Savings: 3M+/year

## Slide 5: Full Pipeline
> layout: content
> section_tag: Case 3
> accent: sunset_orange

### Pipeline Steps
1. AI writing
2. PIL cover generation
3. MD to HTML conversion
4. API push to draft
5. Playwright data collection

## Slide 6: Product Demo
> layout: content
> section_tag: Case 4
> accent: purple

### Data Highlights
- 27+ system capabilities
- 3.2 average usage
- 80% features idle
- 10-14 day onboarding

### Approach
1. Describe interaction scenarios
2. AI generates runnable HTML demo
3. Iterate in 10 minutes

## Slide 7: Key Question
> layout: transition
> subtitle: What do we do with the time saved?

## Slide 8: Two Modes
> layout: content
> section_tag: Thinking
> accent: electric_blue

### Mode A
- Do 3 things in 1 hour each
- AI does 3 things, saves 3 hours
- Do 6 things? 9 things?
- Result: Using AI to accelerate burnout

### Mode B
- Do 3 things, no time to summarize
- AI does 3 things, saves 3 hours
- 2h deep thinking + 1h knowledge building
- Result: Using AI to raise cognitive ceiling

## Slide 9: Value
> layout: section
> section_tag: Value
> accent: electric_blue

### What Matters
- Industry judgment: Is this the right direction?
- Cross-domain thinking: Can we apply patterns from other fields?
- Knowledge accumulation: Can you retrieve today's thinking a year from now?

## Slide 10: Knowledge Base Why
> layout: content
> section_tag: Knowledge Base
> accent: electric_blue

### Stages
- Without AI: Info scattered, forgotten in months
- With AI, no KB: Re-feed context every time, no accumulation
- AI + KB: Persistent, compound-growing knowledge

## Slide 11: Architecture
> layout: content
> section_tag: Knowledge Base
> accent: purple

### Three Layers
1. raw/ - Source materials, immutable, LLM read-only
2. wiki/ - Structured knowledge, maintained by LLM
3. CLAUDE.md - Schema config, tells LLM how to maintain

## Slide 12: Tools
> layout: content
> section_tag: Knowledge Base
> accent: electric_blue

### Recommended Stack
- Obsidian: Local-first, markdown, bidirectional links
- LLM: Ingest (10-15 wiki pages), Query (check index), Lint (health check)

## Slide 13: Getting Started
> layout: content
> section_tag: Knowledge Base
> accent: electric_blue

### Three Steps
1. Install Obsidian, create raw/ + wiki/ directories
2. Ingest: Drop materials into raw/, LLM generates wiki pages
3. Query + Lint: Ask questions, periodic health checks

## Slide 14: Real Example
> layout: content
> section_tag: Knowledge Base
> accent: electric_blue

### My Knowledge Base
- 28 wiki pages
- 11 sources
- 3 domains
- One article generates 10 new wiki pages
- Month-old knowledge instantly retrievable

## Slide 15: Actions
> layout: section
> section_tag: Action
> accent: hot_pink

### Three Actions
- Today: Find one repetitive task to automate
- This week: Set up Obsidian + first wiki page
- Ongoing: Add one item per week

## Slide 16: Summary
> layout: summary
> accent: hot_pink
AI's value is giving you time to think about what matters more.

### Chain
- Four cases demonstrated one pattern
- One question led to two modes
- One answer: personal knowledge base

### Start Path
- Today: Automate one small thing
- This week: Build Obsidian + first wiki
- This month: Form ingest-query habits

## Slide 17: Q&A
> layout: qna
> subtitle: Thanks! | Speaker Name
> accent: electric_blue

### References
- Karpathy - LLM Wiki pattern
- Box CEO on Agent-era software
- Mo Gawdat on AI positioning
""")


def get_templates() -> list[tuple[str, str]]:
    """Return list of (name, description) tuples."""
    descs = {
        "generic": "Generic business presentation (cover + content + summary)",
        "tech_sharing": "Tech talk / knowledge sharing (4 cases + knowledge base)",
    }
    return [(name, descs.get(name, "")) for name in TEMPLATES]


def get_template_content(name: str) -> str | None:
    return TEMPLATES.get(name)
