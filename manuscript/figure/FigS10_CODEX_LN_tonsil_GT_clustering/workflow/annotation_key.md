# Annotation key (manual-review checklist)

| cell_type                                             | CD3           | CD4    | CD8   | CD45RO   | CD20   | CD21   | CD68   | CD11c   | HLA-DR   | CD31   | PanCK   | Ki67   |
|:------------------------------------------------------|:--------------|:-------|:------|:---------|:-------|:-------|:-------|:--------|:---------|:-------|:--------|:-------|
| CD4 T                                                 | +             | +      | -     | +/-      | -      | -      | -      | -       | -/+      | -      | -       | -      |
| CD8 T                                                 | +             | -      | +     | +/-      | -      | -      | -      | -       | -/+      | -      | -       | -      |
| Memory T (CD4 or CD8)                                 | +             | +/-    | +/-   | +        | -      | -      | -      | -       | -/+      | -      | -       | -      |
| B cell                                                | -             | -      | -     | -        | +      | +/-    | -      | -       | +        | -      | -       | -      |
| Proliferating B (germinal centre)                     | -             | -      | -     | -        | +      | +/-    | -      | -       | +        | -      | -       | +      |
| FDC / follicle stroma                                 | -             | -      | -     | -        | -/low  | +      | -      | -       | +/-      | -      | -       | -      |
| Macrophage                                            | -             | -/weak | -     | -        | -      | -      | +      | +/-     | +        | -      | -       | -      |
| Dendritic cell                                        | -             | -/weak | -     | -        | -      | -      | -/low  | +       | +        | -      | -       | -      |
| APC (HLA-DR+ only)                                    | -             | -      | -     | -        | -      | -      | -      | -       | +        | -      | -       | -      |
| Endothelial                                           | -             | -      | -     | -        | -      | -      | -      | -       | -/+      | +      | -       | -      |
| Epithelial                                            | -             | -      | -     | -        | -      | -      | -      | -       | -/+      | -      | +       | +/-    |
| Stromal / Other (no lineage marker)                   | -             | -      | -     | -        | -      | -      | -      | -       | -        | -      | -       | -/+    |
| Mixed / artefact (segmentation spill-over or doublet) | 2+ lineages + |        |       |          |        |        |        |         |          |        |         |        |

- `+` expected positive, `-` expected negative, `+/-` variable or either, `-/+` usually negative, `-/weak` negative to weak, `-/low` negative to low, blank = not informative.
- Not data-driven: general canonical marker expectations for these 12 markers, meant only as a checklist for manual review. Check against your antibody panel and the images.
- Ki67 and CD45RO mark state (proliferation, memory), not lineage: use them to sub-type, not to define the cell type.
- Tonsil panel measures CD3 as `CD3e`; NB02 merged it into `CD3`.
- Mixed / artefact: a cell that looks positive for two or more incompatible lineages (e.g. CD3 and CD20) usually means segmentation spill-over or a doublet, not a real cell type.
