# gmt352-final-project
# GMT 352 Final Project — DiDE Geospatial Monitoring

## Problem Definition
Campus and surrounding areas face uncontrolled waste accumulation, overflow management gaps, and land-cover pressures that degrade local habitats. This project designs a geospatial monitoring and scoring workflow linking field observations with Corine LU/LC layers.

## UN SDG Linkage
Primary alignment with **SDG 15 (Life on Land)**—mapping waste and habitat-stress hotspots supports local degradation indicators—supported by **SDG 11 (Sustainable Cities and Communities)**.

## Legal & Ethical Aspects
Field photos must exclude or blur faces, license plates, and private interiors (KVKK/GDPR compliance). Coordinates are anonymized before sharing, and no restricted or trespassed areas are sampled.


## Mini-World Description
The system models a campus and its surrounding environment where field observers report waste bins, overflow incidents, and environmental conditions with location and timestamp data. These observations are spatially linked to Corine Land Use/Land Cover (LU/LC) classes and graded using a point-based scheme derived from ecological pressure literature.

## System Requirements
- Store field observations with coordinates, timestamp, photo reference, and notes.
- Spatially link each observation to a Corine LU/LC class.
- Calculate and store environmental scores with clear rationales for each post.
- Generate a leaderboard and identify high-risk (negative-score) zones.
- Protect privacy by anonymizing coordinates and excluding faces/license plates.

## Stakeholders (Actors)
- **Field Observer / Student:** Submits geo-tagged observations and views their score on the leaderboard.
- **Cleaning / Environmental Unit:** Views negative-score and overflow hotspots to plan collection routes.
- **Campus / GIS Manager:** Reviews land-cover-based risk reports and monitors chronic problem areas.
- **Evaluator / Researcher:** Audits data quality, queries, and SDG/literature alignment.


## System Diagrams

### Entity–Relationship (ER) Diagram
![ER Diagram](er_diagram.drawio.png)

### Use-Case Diagram
![Use-Case Diagram](use_case_diagram.drawio.png)

### Class Diagram
![Class Diagram](class_diagram.drawio%20(1).png)

### Sequence Diagram
![Sequence Diagram](sequence_diagram.drawio.png)



## Real-Life Dataset Integration

- **Dataset:** CORINE Land Cover (CLC) (reference year: verify the exact CLC edition you downloaded, e.g., CLC 2018) covering the Beytepe campus area, mapped to classes `112`, `141`, `231`, `311`, and `512`.
- **Mapping to Synthetic Records (`seed_data.sql`):** Campus coordinates (`lat_lon`) and zone names (`LOCATION`) are linked to `CORINE_CLASS` codes via `corine_code`, and each `POST_OBSERVATION` receives a `SCORE_RECORD` based on land-cover priority and observation verification.
