# Earlier cleaning trial · 16 December 2026

Codex generated and ran this trial. The student chose to redo the cleaning independently. These results belong to the earlier trial only.

## Trial log

[Original CSVs (v1)](../data/raw/) → Working copies (v2) (local trial `data/cleaned/`)

All steps are reversible. The notebook keeps every original column and writes one working copy per file after the checks pass.

| Step | What changed | Rows or cells affected | File version (before → after) |
| --- | --- | --- | --- |
| 1. Structure | Read identifiers as text and used the correct CSV separators. | 0 values changed | v1 → working copy |
| 2. Format | Added a common YYYY-MM field called `period`. | 80,308 new cells | Working copy |
| 3. Conventions | Checked Eurostat units and residence categories. Kept all groups for verification. | 0 values changed | Working copy |
| 4. NULL values | Kept zeros and blank flags. No missing counts needed filling. | 0 replacements | Working copy |
| 5. Multiple values | Kept the combined Switzerland and Liechtenstein origin label. | 0 splits | Working copy |
| 6. Spelling | Added `provincia_standard` in Lombardia alongside the original name. | 75,172 new cells, 6,351 labels differ | Working copy |
| 7. Disambiguation | Checked geographic codes, including Piemonte’s leading zeros. | 0 corrections | Working copy |
| 8. Duplicates | Rechecked observation keys and exported the four files with comma separators. | 0 rows removed | Working copy → v2 |

**Monza decision.** Only one of the three spellings appeared in each month. The other eleven province names stayed the same. The new column uses [Monza e della Brianza](https://www.provincia.mb.it/export/sites/monza-brianza/doc/amministrazionetrasparente/PIAO/2024_2026/PIAO_2024-2026.pdf#page=3), the province’s official name. The match is inferred because the file has no province code. The original `provincia` field remains available.

## 3. Before and after

| File | Rows before → after | Columns before → after | Missing counts before → after | Duplicate keys before → after |
| --- | ---: | ---: | ---: | ---: |
| Eurostat regional (local trial `data/cleaned/tour_occ_nin2m.csv`) | 4,536 → 4,536 | 12 → 13 | 0 → 0 | 0 → 0 |
| Eurostat national (local trial `data/cleaned/tour_occ_nim.csv`) | 216 → 216 | 11 → 12 | 0 → 0 | 0 → 0 |
| Lombardia (local trial `data/cleaned/lombardia.csv`) | 75,172 → 75,172 | 10 → 12 | 0 → 0 | 0 → 0 |
| Piemonte (local trial `data/cleaned/piemonte.csv`) | 384 → 384 | 20 → 21 | 0 → 0 | 0 → 0 |

Lombardia has 14 original province labels and 12 standardized labels. The notebook compared every original field after export and repeated the check on five random rows per file. For a manual check, compare Lombardia indices 7308, 49099 and 60445, one per spelling. The four indicator files were identical after recalculation from the cleaned Eurostat copies.

