---
name: evaluation
description: Skill for grading mock interview responses using standardized rubric guidelines.
metadata:
  version: 1.0.0
---

# Evaluation Skill

## Overview
This skill provides scoring rubrics, sample answer grading configurations, and scripts to format raw grades into analytical feedback reports.

## Directory Structure
- `templates/`: Templates for grading prompts and scorecard formats.
- `references/`: Standardized rubrics (e.g. Google technical grade thresholds, communication rubrics).
- `scripts/`: Python tools to compute average scores or parse grading JSON reports.

## Guidelines
1. Scores must be integer values between 1 and 10.
2. Strengths and weaknesses must be specific to the candidate's answers, referencing specific timestamps or key terms in the transcript.
