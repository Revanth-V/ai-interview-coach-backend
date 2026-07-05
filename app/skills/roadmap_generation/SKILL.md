---
name: roadmap_generation
description: Skill for sequencing, pacing, and structuring customized learning roadmaps.
metadata:
  version: 1.0.0
---

# Roadmap Generation Skill

## Overview
This skill provides structuring models to divide study plans logically according to time constraints (e.g. 7 days vs 60 days) and suggest high-quality learning resources.

## Directory Structure
- `templates/`: Templates for structuring weeks, milestones, or learning topics.
- `references/`: Curated learning links, database index of recommended online courses/materials, and topic sequencing principles.
- `scripts/`: Python scripts to validate that generated roadmaps fit the available days parameter.

## Guidelines
1. Ensure the timeline generated matches the `days_available` parameter in the user profile.
2. Group related topics (e.g. Caching, Load Balancing, CDN under "Scale") for cohesive preparation.
