# Appendix A · Generative AI usage

I reviewed all ten exercise reports and all seven notebooks. These tables follow slides 19 and 20 of the [presentation](https://docs.google.com/presentation/d/1mgWUAJBPPLr6frgTN4HRSzDFIww5VvlA9VBgunC72HM/edit). Dates refer to December 2026. The [detailed log](README.md) records the prompts, iterations and decisions, including suggestions I rejected.

## Data discovery, preparation and analysis

| Phase and date | Tool and model | Prompt and iterations | Verification and outcome | Conversation |
| --- | --- | --- | --- | --- |
| Setup 15 Dec | Codex GPT-6 | “First inspect the existing repository” followed by the Exercise 1 statement. | Used the repository structure and revised the personal statement. | [C1](https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4) |
| Find 16–17 Dec | Codex GPT-6 and ChatGPT | After ChatGPT suggested datasets, I asked Codex to retrieve monthly series “using OpenSDMX”. | I chose three tables with matching coverage and excluded the provincial files. | [C1 · OpenSDMX](https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4) |
| Clean 16–20 Dec | Codex GPT-6 | “now lets work on cleaning” then “critically evaluate my exploration”. | I reviewed the cleaning notebooks and kept the final mappings. All 9,288 counts matched the source data. | [C1](https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4) · [Code help](https://chatgpt.com/s/cx_6b24659c1b748191ad251bc488fcc8cc) |
| Merge 20 Dec | Codex GPT-6 | “lets use three shared columns” with specified keys and checks. | Used the generated join. Exercise 6 records 4,536 matches and five manual checks. | [C4](https://chatgpt.com/s/cx_6b284edd92448191afc240e9dabf1b16) |
| Analyse 16–21 Dec | Codex GPT-6 | “compare possible indicators” then request separate analysis and sensitivity checks. | I reviewed the seasonal indicators and the comparison with and without 2025 in Notebook 04. | [C1](https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4) · [C3](https://chatgpt.com/s/cx_6b2809b33f34819189096c2d6241530c) · [C5](https://chatgpt.com/s/cx_6b285b1e68d48191b5c8bb6e0f3ab62c) |

## Visualisation, presentation and verification

| Phase and date | Tool and model | Prompt and iterations | Verification and outcome | Conversation |
| --- | --- | --- | --- | --- |
| Charts 21–23 Dec | Codex GPT-6 | “Keep only the three main visualisations” followed by “what about new graphs”. | I chose Tableau for the scatterplot and reviewed the 123 of 126 result against the regional shares. | [C6](https://chatgpt.com/s/cx_6b295ce638208191ac66e85ffad8b81f) · [C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda) |
| Reports 15–23 Dec | Codex GPT-6 and ChatGPT | “Compare their approaches” and “document this part”. Revise Exercise 8 and format reports. | I reviewed each exercise report. ChatGPT helped refine the wording of Exercise 8. | [C1](https://chatgpt.com/s/cx_6b26efdc74308191b1e098d0adebfdc4) · [C3](https://chatgpt.com/s/cx_6b2809b33f34819189096c2d6241530c) · [C4](https://chatgpt.com/s/cx_6b284edd92448191afc240e9dabf1b16) · [C5](https://chatgpt.com/s/cx_6b285b1e68d48191b5c8bb6e0f3ab62c) · [C6](https://chatgpt.com/s/cx_6b295ce638208191ac66e85ffad8b81f) · [C7](https://chatgpt.com/s/t_6b2ad3aa708881918d5a64a263cbb646) · [C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda) |
| Video 22–23 Dec | Codex GPT-6, VoxCPM2 | Adapt the script to my voice sample. Add winter and regional profiles. | I watched the finished video and reviewed the narration and regional comparisons. | [C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda) |
| Accessibility 23 Dec | Codex GPT-6 | Check contrast, colour simulations and alternative text for eight charts. | I reviewed the accessibility report covering five revised Matplotlib figures and 24 Tableau axis labels. | [C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda) |
| Final report 24 Dec | Codex GPT-6 | “Use the colours already present in your charts.” Revised the draft using the 20-slide plan. | Codex formatted the 20 slides and checked the 123 of 126 result against the regional data. | [Final report](https://chatgpt.com/s/cx_6b2d0da4cfe88191ba474420f7ce0626) |
