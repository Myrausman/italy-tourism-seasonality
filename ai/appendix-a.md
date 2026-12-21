# Appendix A · Working groups for the report

Use the [detailed log](README.md) for dates, prompt excerpts and iterations. These groups are a draft. The separate ChatGPT conversation link (C2) is pending.

- **[C1 · Codex project conversation][codex]** · GPT-6, link provided on 19 December 2026. [Partial setup record](conversations/2026-12-15-setup.md).
- **C2** · ChatGPT, dataset discovery reported by Maira. Confirm the model, dates, wording and outcomes from the original chat.
- **[C3 · Notebook 03 and Exercise 5][analysis-chat]** · Codex, GPT-6, link provided on 20 December 2026.
- **[C4 · Exercise 6][merge-chat]** · Codex, GPT-6, 20 December 2026.
- **[C5 · Notebook 04 and Exercise 7 setup][indicators-chat]** · Codex, GPT-6, 20 December 2026.
- **[C6 · Exercise 7 visualisation experiments][visualisations-chat]** · Codex, GPT-6, 21 December 2026.

Keep the complete project conversations. For each final row, link directly to the applicable conversation and give the date and a searchable prompt excerpt. A conversation link can appear in several rows. Test reader access before submission.

| Chat | Purpose and prompt cue | Decision or output | What to check personally |
| --- | --- | --- | --- |
| [C1][codex] | Setup and course audit · “First inspect the existing repository” | Private working repository, linked methodology and report outline | Compare the outline and requirements with the course template |
| [C1][codex] | Agreement · “this is the exercise 1” | Personal statement revised after student input | Check the version and whether the statement reflects actual use |
| C2 | Dataset discovery · exact prompt pending | Confirm which suggestions were used | Open the publisher pages and compare coverage |
| [C1][codex] | Discovery and retrieval · “using OpenSDMX” | Two main Eurostat files, two supplementary CKAN files, ISTAT arrivals archived for Q1 | Compare a raw observation and definitions with the publisher |
| [C1][codex] | Exploration and quality · “three consistency checks” | Eurostat checks grouped together, ISTAT codes compared and simpler cleaning plan requested | Inspect raw rows, flags and one residence total |
| [C1][codex] | Exercise 4 · “critically evaluate my exploration” | Maira selected the fields and mappings, ran the notebooks and reviewed outputs. Codex checked v1 against the originals and drafted the report. | Compare the documented sample pairs and log with the notebook outputs |
| [C1][codex] | Cleaning trial · “now lets work on cleaning” | Restricted trial rejected. Maira chose to do cleaning herself with selective coding help | Record why AI was initially used, what was checked and why the trial was rejected |
| [C1][codex] | Analysis · “compare possible indicators” | Student chose periods, cases and CV. Preliminary calculations await review | Recalculate one share and check the winter boundaries |
| [C1][codex] | Report drafting · “linking it in 1 md file” | Source credits, context, Q1 and data trail drafted | Compare credits to publisher terms and follow one number to its source |
| [C3][analysis-chat] · 20 Dec 2026 | Notebook 03 · “Confirm the analytical data is ready” | Maira supplied the initial code and interpreted the results herself. Codex revised the code, computed summer shares and provided preliminary interpretations. | Document the reason for AI assistance and the independent numerical checks. |
| [C3][analysis-chat] · 20 Dec 2026 | Exercise 5 and documentation · “Compare their approaches” | Maira supplied the introduction, ISTAT and Eurostat sections, sources, comparison and limitations for the revised [report](../exercises/05-quality-comparison.pdf). Codex verified figures and edited the text. Maira chose complementary assessments for arrivals and nights, replacing Codex’s initial preference for ISTAT. | Check the final text against both publishers’ methods. |
| [C4][merge-chat] · 20 Dec 2026 | Exercise 6 · “lets use three shared columns” (Restricted) | Maira selected the regional sources, three keys, expected size and checks. Codex wrote and ran the join, verified counts and documented the method. | The [merge log](../exercises/06-merge-log.md) records independent verification of all 4,536 pairs and five manual checks. Reason for using AI pending. |
| [C5][indicators-chat] · 20 Dec 2026 | [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb) · “make one thing clearer” (Restricted) | Maira selected the indicators, requested a separate notebook and proposed the 2025 sensitivity comparison. Codex implemented the calculations, charts and draft interpretations. | Record the reason for AI assistance and independent checks of the [two periods](../docs/data-trail.md#including-2025). |
| [C6][visualisations-chat] · 21 Dec 2026 | [Exercise 7](../exercises/exercise_7_visualisation_log.md) · “Keep only the three main visualisations” | I drew the sketch, created the RAWGraphs charts and decided which five charts to keep and which one to drop. Codex prepared the Matplotlib figures and documented the comparisons. | I still need to verify the 123 of 126 finding against the [regional shares](../data/processed/regional_summer.csv). |

## Notebook 03 · Numerical checks to document

The [Learning Agreement](https://elearning.unimib.it/mod/page/view.php?id=1722584) permits analysis code assistance and classifies AI-computed results and interpretation as Restricted. Maira confirmed that she interpreted the results herself. The numerical checks below remain to be documented.

- Recalculate Calabria’s 2024 summer shares from the twelve monthly `TOTAL` rows for `ITF6` in each regional file. Compare the results with the [worked example](../docs/data-trail.md#calabria-in-2024).
- Verify the highest share for each measure and year across the 21 areas.

## Recording a check

Maira prefers practical next steps. Record independent checks when she reports them. Use this sentence to keep the record brief.

> On [date] I checked [claim] against [specific source, rows or calculation]. I found [result], so I [accepted, changed or rejected] the suggestion because [reason].

A preference or correction documents judgment. A comparison with evidence documents verification. Keep both when they occur together.

[codex]: https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4
[analysis-chat]: https://chatgpt.com/s/cx_6b2809b33f34819189096c2d6241530c
[merge-chat]: https://chatgpt.com/s/cx_6b284edd92448191afc240e9dabf1b16
[indicators-chat]: https://chatgpt.com/s/cx_6b285b1e68d48191b5c8bb6e0f3ab62c
[visualisations-chat]: https://chatgpt.com/s/cx_6b295ce638208191ac66e85ffad8b81f
