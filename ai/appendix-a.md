# Appendix A · Working groups for the report

Use the [detailed log](README.md) for dates, prompt excerpts and iterations. These groups are a draft. The separate ChatGPT conversation link (C2) is pending.

- **[C1 · Codex project conversation][codex]** · GPT-6, link provided on 19 December 2026. [Partial setup record](conversations/2026-12-15-setup.md).
- **C2** · ChatGPT, my dataset discovery conversation. Confirm the model, dates, wording and outcomes from the original chat.
- **[C3 · Notebook 03 and Exercise 5][analysis-chat]** · Codex, GPT-6, link provided on 20 December 2026.
- **[C4 · Exercise 6][merge-chat]** · Codex, GPT-6, 20 December 2026.
- **[C5 · Notebook 04 and Exercise 7 setup][indicators-chat]** · Codex, GPT-6, 20 December 2026.
- **[C6 · Exercise 7 visualisation experiments][visualisations-chat]** · Codex, GPT-6, 21 December 2026.
- **[C7 · Critical feedback on Exercise 8][feedback-chat]** · ChatGPT response shared on 22 December 2026.
- **[C8 · Synchronise project documentation][sync-chat]** · Codex GPT-6, shared 23 December 2026. Covers the Exercise 8 documentation update, Exercise 9 video and seasonal charts, Exercise 11 checks and advice on updating Exercise 7.

Keep the complete project conversations. For each final row, link directly to the applicable conversation and give the date and a searchable prompt excerpt. A conversation link can appear in several rows. Test reader access before submission.

## Grouped entries for the PDF

Dates refer to December 2026. The [full log](README.md) preserves the individual prompts and decisions. Items marked pending still need my own evidence.

| Phase and date | Tool and conversation | Prompt and purpose | Outcome and verification |
| --- | --- | --- | --- |
| Setup and agreement, 15 Dec | Codex GPT-6 · [C1][codex] | “First inspect the existing repository” and “this is the exercise 1” | I used the project structure and revised my [personal statement](../exercises/01-learning-agreement.pdf). I will check it against the agreement version. |
| Find, date pending | ChatGPT · C2 | Dataset discovery. Exact prompt, model and link pending. | I need to identify which suggestions I used and how I checked them. |
| Find, 16–17 Dec | Codex GPT-6 · [C1][codex] | “using OpenSDMX” · Search and retrieval | I kept three ISTAT and Eurostat tables for their coverage. I excluded the provincial CKAN files from the analysis. My source spot checks remain to be recorded. |
| Clean, 16–20 Dec | Codex GPT-6 · [C1][codex] | “now lets work on cleaning” and “critically evaluate my exploration” | I rejected the early cleaning trial, selected the final fields and mappings, ran the notebooks and reviewed their outputs. The [cleaning report](../exercises/04-cleaning-report.pdf) records the automated checks. My reason and sample verification for the restricted trial are pending. |
| Integrate, 20 Dec | Codex GPT-6 · [C4][merge-chat] | “lets use three shared columns” | I specified the sources, keys and checks. Codex wrote the join. The [merge log](../exercises/06-merge-log.pdf) records 4,536 matching pairs and five manual checks. My reason for using AI for this restricted task is pending. |
| Analyse, 16–21 Dec | Codex GPT-6 · [C1][codex], [C3][analysis-chat], [C5][indicators-chat], follow-up link pending | “compare possible indicators”, “make one thing clearer” and “if previous stages are not complete then do it” | I selected the periods, regions and indicators, interpreted Notebook 03 and requested a separate analysis and sensitivity check. Codex calculated indicators including winter shares and drafted interpretations. I still need to record my reasons and independent checks for these restricted uses. |
| Visualise, 21–23 Dec | Codex GPT-6 · [C6][visualisations-chat], [C8][sync-chat] | “Keep only the three main visualisations” and “what about new graphs” | I drew the sketch, made the RAWGraphs charts and decided which five charts to keep initially and which one to drop. Codex produced the Matplotlib code and documented the [experiments](../exercises/07-visualisation-experiments.pdf). I later selected Tableau for the PDF scatterplot. Codex suggested how to record the additional tests. I still need to verify the 123/126 result personally. |
| Present, 15–22 Dec | Codex GPT-6 · [C1][codex], [C3][analysis-chat], [C4][merge-chat], [C5][indicators-chat], [C6][visualisations-chat], [C8][sync-chat], follow-up link pending | “Compare their approaches” and “document this part” | I supplied the revised quality comparison and chose complementary assessments for arrivals and nights. Codex helped edit the report and organise the evidence. I supplied the revised Exercise 8 text for Codex to align the README, notebooks and progress report. I will check the final wording against the publisher documents and course template. |
| Present, date pending (Allowed) | ChatGPT · [C7][feedback-chat] | Critical feedback on my [Exercise 8 draft](../exercises/08-research-questions.pdf). | Numerical results and linked charts were not independently verified during this review. |
| Present, 22–23 Dec | Codex GPT-6, animate-pls, VoxCPM2, faster-whisper · [C8][sync-chat] | [Exercise 9](../exercises/09-video-story-and-script.pdf) · “using my voice i want you to record whole script for me and tones” | I discovered [animate-pls by samadpls](https://github.com/samadpls/animate-pls) and suggested using it. I proposed narration, drafted a five-part script and revised the ending to include winter shares and three tourism calendars. I recorded the opening and authorised synthesis from my own sample in writing. Codex helped adapt the script, verify the indicators, animate the charts and generate the music and remaining narration. I watched the final video. I still need to document my checks of the voice and results. |
| Visualize and Present, 23 Dec | Codex GPT-6 · [C8][sync-chat] | [Exercise 11](../exercises/11-accessibility-report.pdf) · Check the Tableau and Matplotlib charts | Codex assisted with chart critique, contrast measurements, colour simulations and draft alternative text. A follow-up covered eight charts, five revised Matplotlib figures, a recheck of all 24 Tableau axis labels and a tagged review PDF. The follow-up link is pending. My independent review is pending. |
| Present, 23 Dec | Codex GPT-6 · Follow-up link pending | Review chart overlap and update the repository | I chose six main and two supplementary figures. Codex helped document the decisions and revise the [communication plan](../exercises/10-communication-plan.pdf). Codex also checked the exercise records against my Google Docs drafts and reran the notebooks. I requested a PDF for each exercise. Codex organised and formatted the reports and used the final captions for the Exercise 9 transcript. I still need to confirm my audience and message. |

## Checks to record before submission

- Confirm the C2 discovery details and add a link or export for the follow-up covering the winter analysis. Check reader access to each conversation.
- Recalculate the [Calabria example](../docs/data-trail.md#calabria-in-2024), the regional leaders and the 123/126 count from unrounded values.
- Check the regional indices, CVs, residence profiles and [2025 sensitivity comparison](../docs/data-trail.md#including-2025). Check the [winter boundaries and totals](../docs/data-trail.md#winter-nights-in-202425) separately.
- For each restricted use, record why I chose AI, the source and calculation I checked, the result, and what I accepted, changed or rejected. The [Learning Agreement](https://elearning.unimib.it/mod/page/view.php?id=1722584) requires independent verification.

[codex]: https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4
[analysis-chat]: https://chatgpt.com/s/cx_6b2809b33f34819189096c2d6241530c
[merge-chat]: https://chatgpt.com/s/cx_6b284edd92448191afc240e9dabf1b16
[indicators-chat]: https://chatgpt.com/s/cx_6b285b1e68d48191b5c8bb6e0f3ab62c
[visualisations-chat]: https://chatgpt.com/s/cx_6b295ce638208191ac66e85ffad8b81f
[feedback-chat]: https://chatgpt.com/s/t_6b2ad3aa708881918d5a64a263cbb646
[sync-chat]: https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda
