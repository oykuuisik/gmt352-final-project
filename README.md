# gmt352-final-project
# GMT 352 Final Project — Geospatial Monitoring and Scoring System

## Problem Definition
University campuses and surrounding peri-urban areas face recurring waste accumulation, overflow management gaps, and land-cover pressures that degrade local habitats. In this project, I built a relational database prototype that connects field observations with CORINE Land Cover (CLC) reference classes (112, 141, 231, 311, 512) and scoring records to support environmental monitoring and triage. The schema, seed data, and queries are already tested in PostgreSQL, though live field measurements and a real spatial join are still future work.

## UN SDG Linkage
SDG 15 (Life on Land) is the main focus because linking observations to CLC classes—such as forest and water-adjacent zones—helps track habitat sensitivity. SDG 11 (Sustainable Cities and Communities) supports this through observation counts, priority scores, and daily reporting trends as proxy indicators..

## Legal & Ethical Aspects
Field photos must exclude or blur faces, license plates, and private interiors (KVKK/GDPR compliance). Coordinates are anonymized before sharing, and no restricted or trespassed areas are sampled.


## Mini-World Description
The system models a campus and its surroundings where observers record geo-tagged entries with coordinates, a timestamp, a photo reference, and notes. Each location links to a CORINE Land Cover class through relational keys, and each observation pairs with a score record holding points and a short rationale for review and triage.

## System Requirements
Store field observations with coordinates, timestamp, photo reference, and notes.
Link locations and observations to CORINE Land Cover classes via relational keys (a PostGIS spatial join is left for future work).
Store priority or environmental scores with clear rationales.
Run analytical queries for class summaries, role averages, top observations, missing-score checks, and daily trends.
Keep privacy safeguards in place and respect PostgreSQL constraints, including quoting the reserved USER table name.

## Stakeholders (Actors)
Field Observer / Student (student, volunteer): Submits geo-tagged observations and checks their standing.
Cleaning / Environmental Unit (staff): Reviews high-priority or overflow spots to plan pickup routes.
Campus / GIS Manager: Looks over land-cover risk summaries and recurring problem zones.
Evaluator / Researcher (researcher): Audits data quality, query results, missing scores, and literature alignment.

## Literature Reference & Design Alignment
Reference: Laso Bayas, J. C., See, L., Bartl, H., Sturn, T., Karner, M., Fraisl, D., Moorthy, I., Busch, M., van der Velde, M., & Fritz, S. (2020). Crowdsourcing LUCAS: Citizens Generating Reference Land Cover and Land Use Data with a Mobile App. Land, 9(11), 446. https://doi.org/10.3390/land9110446

## System Diagrams

### Entity–Relationship (ER) Diagram
![ER Diagram](er_diagram.drawio.png)

### Use-Case Diagram
![Use-Case Diagram](use_case_diagram.drawio.png)

### Class Diagram
![Class Diagram](class_diagram.drawio%20(1).png)

### Sequence Diagram
![Sequence Diagram](sequence_diagram.drawio.png)



Database & Queries
schema.sql: Relational schema for USER, LOCATION, CORINE_CLASS, POST_OBSERVATION, and SCORE_RECORD.
generate_seed.py & seed_data.sql: Synthetic seed dataset (200 rows per table; 1,000 rows total).
queries.sql: Five analytical queries supporting prioritization, role/zone summaries, and data-quality checks.
