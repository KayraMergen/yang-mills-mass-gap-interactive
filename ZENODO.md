# Zenodo / DOI Registry

The project uses Zenodo version records for reproducible software snapshots. The
project-level Concept DOI remains stable across versions, while each archived
release receives its own exact DOI.

## Persistent identifiers

### Exact archived release — v6.0.0
- DOI: `10.5281/zenodo.22754261`
- URL: https://doi.org/10.5281/zenodo.22754261
- Release date: 2026-09-14

Use this DOI when citing or reproducing the exact v6.0.0 software archive.

### Previous exact archived release — v5.0.1
- DOI: `10.5281/zenodo.22739746`
- URL: https://doi.org/10.5281/zenodo.22739746

Use this DOI only when citing or reproducing the historical v5.0.1 snapshot.

### All versions / Concept DOI
- DOI: `10.5281/zenodo.22739745`
- URL: https://doi.org/10.5281/zenodo.22739745

Use the Concept DOI when referring to the evolving project as a whole. It is the
stable project-level identifier used by the dynamic Zenodo badge.

## Author identity

- Baran Çolakoğlu
- ORCID: https://orcid.org/0009-0001-9217-0917

## Repository

https://github.com/KayraMergen/yang-mills-mass-gap-interactive

## Release discipline

- Exact-version citation metadata (`CITATION.cff`, BibTeX, release notes and the
  visible archive link) must use the DOI assigned to that exact release.
- The Concept DOI must not be substituted for an exact-version DOI in a
  reproducibility citation.
- Historical exact DOIs remain valid and must never be relabeled as newer
  versions.
- A GitHub release and a Zenodo version record should describe the same frozen
  software state.

The v6.0.0 record was prepared manually as a new version of the existing Zenodo
record so that its DOI could be reserved and embedded in the archived files
before publication.

## Shape-space research supplement (2026-12-21)

The live website and repository contain a newer, **unarchived** research supplement
at commit `967e1a8a639a5e299ef0da0c9be53a487594f0aa` (shape-su3-r1).
The website now features the all-versions concept DOI
[10.5281/zenodo.22739745](https://doi.org/10.5281/zenodo.22739745)
as the persistent project identifier. This **does not** mean the new supplement
has been deposited in Zenodo. The v6.0.0 DOI remains attached only to v6.0.0.

### Zenodo publication checklist for the account owner

1. Open the [existing v6.0.0 record](https://zenodo.org/records/22754261) while signed in and select **New version** (not New upload).
2. Include the updated source snapshot and research notes (especially
   `SHAPE_SPACE.md`, `assets/js/shape-space.js`, `assets/css/shape-space.css`,
   `scripts/test-shape-space.cjs`, `index.html`, `markov.html`).
3. Reserve a **new version DOI**, then update the exact-version fields in
   `CITATION.cff`, the website citation text, BibTeX, release notes and
   this register before finalizing the archive. Do not overwrite historical DOI metadata.
4. Describe the project as an interactive research programme with exact finite-graph
   examples and a proposed interacting strong-coupling bound **pending independent
   proof audit**, not a solution of the continuum Clay problem.
5. Publish the new Zenodo version and verify the DOI resolves to the exact files.

No Zenodo publication is claimed as of this note.
