---
name: render-verified-technical-document
description: Create or revise layout-sensitive technical documents when both content fidelity and rendered visual quality must be verified before delivery.
---

# Render-Verified Technical Document

Produce a document that is accurate in source form and usable in its final rendered form.
Apply this workflow to reports, resumes, specifications, manuals, PDFs, slide decks,
and other artifacts where layout affects meaning or credibility.

## Define the Output Contract

Confirm or infer:

- Final format, page or slide constraints, and target audience.
- Required sections, fixed wording, names, dates, and terminology.
- Template, brand, accessibility, and language requirements.
- Whether the editable source, rendered output, or both must be delivered.
- The authoritative input when sources disagree.
- The expected review environment, such as print, desktop, or mobile.

Preserve explicitly fixed text exactly.
Do not shorten official titles, course names, standards, or product identifiers without permission.

## Inspect Before Editing

Read the complete source and identify its structure before changing layout.
For an existing document, inspect styles, page geometry, headers, footers,
cross-references, embedded assets, and generated fields.
For a reference artifact, derive hierarchy, spacing, typography, and alignment patterns.
Do not assume the editable source and rendered output currently match.

Record any missing fonts, linked media, external templates, or unsupported features.
Choose substitutions only when they preserve meaning and visual hierarchy.

## Build Content and Layout Together

1. Create a content outline that fits the requested physical constraints.
2. Assign styles or reusable layout rules instead of formatting every element ad hoc.
3. Establish page size, margins, grid, type scale, spacing, and color tokens.
4. Place high-priority information where the audience will find it first.
5. Keep tables, figures, captions, and references close to the content they support.
6. Use consistent alignment for repeated fields such as dates, roles, and qualifications.
7. Prevent dense text from becoming illegible merely to satisfy a page limit.
8. Preserve source traceability for factual and technical claims.

Prefer a simpler hierarchy over decorative complexity.
Use whitespace deliberately, but do not leave large accidental gaps that imply missing content.

## Generate the Deliverable

Use the document's native or intended generation path when available.
Keep source files, generated files, and temporary render assets distinct.
Capture warnings from compilation, conversion, font substitution, or missing references.
Do not deliver a stale rendered file after editing the source.

For automated generation, make layout values explicit and deterministic where practical.
Avoid machine-specific absolute paths, undocumented fonts, or hidden external dependencies.

## Render and Inspect Visually

Render the complete artifact after every material layout revision.
Inspect every page or slide at a readable scale, including:

- Clipping, overflow, overlap, and off-page elements.
- Orphans, widows, awkward page breaks, and split tables.
- Alignment of repeated labels, values, dates, and columns.
- Font substitution, missing glyphs, and inconsistent text weight.
- Image resolution, aspect ratio, captions, and color contrast.
- Header, footer, page number, link, and cross-reference behavior.
- Empty pages, stale fields, duplicated sections, and hidden content.
- Readability in the intended display or print context.

Do not accept a document solely because the source compiles or exports.

## Verify Semantics and Metadata

Extract or search rendered text when possible to confirm content is present and selectable.
Check page or slide count, file type, filename, title metadata, author metadata,
and embedded branding for stale or unintended values.
Compare critical names, dates, numbers, units, and links with the authoritative source.
Verify that visual emphasis does not change the intended meaning.

If accessibility is in scope, check reading order, meaningful link text,
alternative text, heading structure, contrast, and non-color cues.

## Document Invariants

- Fixed content remains exact unless change is authorized.
- The latest source and rendered output correspond to the same revision.
- No material content is clipped, hidden, or rendered outside the page.
- Repeated structures use consistent alignment and styles.
- Tables and figures retain readable labels, units, and captions.
- Branding, metadata, and filenames belong to the intended deliverable.
- Public outputs contain no private notes, local paths, or hidden review comments.
- A page constraint never justifies factual omission or unreadable typography.

## Quality Gates

Do not mark the artifact complete until:

- Generation succeeds without unexplained warnings.
- Every rendered page or slide has been visually inspected.
- Critical content has been checked against its source.
- Page count and physical constraints are satisfied.
- Links, references, and generated numbering work as intended.
- Temporary files and reviewer-only notes are excluded from the deliverable.
- The final filename and format match the user's request.

When a gate fails, identify the affected page or section and keep the status provisional.

## Reporting Contract

Provide:

1. The finished artifact and editable source when requested.
2. A short description of substantive content or layout changes.
3. Render and visual-inspection status, including page or slide count.
4. Any substitutions, warnings, or features that could not be verified.
5. The exact file intended for delivery.

Do not force the user to infer which output is current.

## Boundaries

This skill does not authorize changing factual content to improve layout,
adding unrequested claims or branding, or uploading the artifact publicly.
Do not overwrite an authoritative source when a new output file is safer.
Ask before removing signatures, annotations, tracked changes, accessibility features,
or other content whose ownership or purpose is unclear.
