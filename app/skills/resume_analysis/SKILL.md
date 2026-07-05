---
name: resume_analysis
description: Skill for extracting candidate history, skills, experience level, and identifying gaps.
metadata:
  version: 1.0.0
---

# Resume Analysis Skill

## Overview
This skill provides specific capabilities for extracting structured entities and text from resumes, matching them against target role parameters, and generating detailed recommendations.

## Directory Structure
- `templates/`: Contains templates for parser prompts, prompt instructions, or formatting layouts.
- `references/`: Standard rubrics, role descriptions, and sample resume formats.
- `scripts/`: Python utility scripts to clean extracted text or convert files.

## Guidelines
1. Keep the parsing process privacy-compliant. Remove email, phone number, and physical addresses.
2. Cross-reference candidate experience with target job definitions stored in `references/`.
