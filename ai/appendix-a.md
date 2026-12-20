# Appendix A · Working groups for the report

Use the [detailed log](README.md) for dates, prompt excerpts and iterations. These groups are a draft. The separate ChatGPT conversation link (C2) is pending.

- **[C1 · Codex project conversation][codex]** · GPT-6, link provided on 19 December 2026. [Partial setup record](conversations/2026-12-15-setup.md).
- **C2** · ChatGPT, dataset discovery reported by Maira. Confirm the model, dates, wording and outcomes from the original chat.

The 20 December entries require confirmation that the shared C1 link includes those exchanges. Keep the complete project conversations. For each final row, link directly to the applicable conversation and give the date and a searchable prompt excerpt. A conversation link can appear in several rows. Test reader access before submission.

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
| Link pending · 20 Dec 2026 | Notebook 03 · “Confirm the analytical data is ready” | Maira supplied the draft, flagged a pandas warning and requested all three previews. Codex revised the code, computed summer shares and drafted interpretations. | Record the reason for restricted use, reproduce a share and assess the conclusions against the data. |
| Link pending · 20 Dec 2026 | Exercise 5 and documentation · “Compare their approaches” | Codex drafted the publisher comparison and updated project documentation. | Check both publishers’ methods and justify the preferred approach. |

## Notebook 03 · Personal verification pending

The [Learning Agreement](https://elearning.unimib.it/mod/page/view.php?id=1722584) permits analysis code assistance and classifies AI-computed results and interpretation as Restricted. The following checks are pending.

- Recalculate Calabria’s 2024 summer shares from the twelve monthly `TOTAL` rows for `ITF6` in each regional file. Compare the results with the [worked example](../docs/data-trail.md#calabria-in-2024).
- Check which region ranked first for each measure in each year. Explain how the 2025 coverage change limits interpretation.

## Recording a check

Maira prefers practical next steps. Record independent checks when she reports them. Use this sentence to keep the record brief.

> On [date] I checked [claim] against [specific source, rows or calculation]. I found [result], so I [accepted, changed or rejected] the suggestion because [reason].

A preference or correction documents judgment. A comparison with evidence documents verification. Keep both when they occur together.

[codex]: https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4
