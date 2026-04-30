"""Prompt templates for AI-based outline optimization."""

from __future__ import annotations

OUTLINE_GENERATION_PROMPT = """\
You are a presentation structure expert. Given a topic description, generate a structured JSON outline for a PowerPoint presentation.

Topic: {topic}

Requirements:
- Generate 10-20 slides
- Each slide should have a clear purpose
- Use these layout types: cover, content, case_study, table, summary, qna, transition, section
- Include speaker notes for key slides
- Use Chinese (中文) for content unless specified otherwise
- Be specific with metrics, examples, and actionable content

Output format (valid JSON):
{{
  "config": {{
    "title": "Presentation Title",
    "author": "",
    "date": "",
    "theme": "{theme}"
  }},
  "slides": [
    {{
      "page_num": 1,
      "layout_type": "cover",
      "title": "Main Title",
      "subtitle": "Subtitle line",
      "body_lines": ["Author | Date"],
      "accent_color": "hot_pink"
    }},
    {{
      "page_num": 2,
      "layout_type": "content",
      "title": "Slide Title",
      "section_tag": "Section Name",
      "quote": "Key quote or insight",
      "body_lines": ["Point 1", "Point 2", "Point 3"],
      "accent_color": "electric_blue"
    }},
    {{
      "page_num": 3,
      "layout_type": "case_study",
      "title": "Case Study Title",
      "subtitle": "Brief description",
      "section_tag": "Case 1",
      "pain_points": ["Pain point 1", "Pain point 2"],
      "solution_steps": ["Step 1", "Step 2", "Step 3"],
      "quote": "Key insight quote",
      "metrics": [{{"label": "Metric Name", "value": "85%"}}],
      "accent_color": "hot_pink"
    }}
  ]
}}

Accent colors available: hot_pink, electric_blue, sunset_orange, purple, red, turquoise, magenta, yellow

Generate the outline now. Output ONLY valid JSON, no other text."""


OUTLINE_REFINEMENT_PROMPT = """\
You are a presentation structure expert. Refine the following outline to improve its structure, balance, and flow.

Original outline:
{outline}

Requirements:
- Keep the same general structure and topic
- Improve slide titles to be more engaging
- Ensure logical flow between slides
- Balance content density across slides
- Add speaker notes where missing
- Fix any inconsistencies

Output the refined outline as valid JSON in the same format. Output ONLY valid JSON, no other text."""
