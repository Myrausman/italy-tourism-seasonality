# Beyond Summer · Exercise PDFs

Maira Usman · Data Visualization 2026/27 · University of Milano-Bicocca

Each exercise has one PDF. Exercise 9 includes a video and English captions. The [project progress report](../report/progress.md) records the remaining checks.

| No. | Exercise | Course status |
| --- | --- | --- |
| 01 | [Personal learning agreement](01-learning-agreement.pdf) | Mandatory |
| 02 | [Finding open data with CKAN](02-ckan.pdf) | Optional |
| 03 | [Tourism statistics with OpenSDMX](03-opensdmx.pdf) | Optional |
| 04 | [Data quality and cleaning](04-cleaning-report.pdf) | Mandatory |
| 05 | [Publisher quality comparison](05-quality-comparison.pdf) | Optional |
| 06 | [Merging regional arrivals and overnight stays](06-merge-log.pdf) | Optional |
| 07 | [Visualisation experiments and selection](07-visualisation-experiments.pdf) | Mandatory |
| 08 | [How my research questions changed](08-research-questions.pdf) | Optional |
| 09 | [Beyond Summer · Video story and narration script](09-video-story-and-script.pdf) | Optional |
| 10 | [Communication plan (draft)](10-communication-plan.pdf) | Optional |
| 11 | [Accessibility report for eight charts](11-accessibility-report.pdf) | Mandatory |

## Exercise 9

[Watch Beyond Summer (90 seconds)](https://raw.githubusercontent.com/Myrausman/italy-tourism-seasonality/main/exercises/09-alternative-output/beyond-summer-seasons.mp4) · [Video file](09-alternative-output/beyond-summer-seasons.mp4) · [English captions](09-alternative-output/seasons.srt) · [Selected frames](09-alternative-output/stills/)

## Supporting evidence

[Source data](../data/README.md) · [Analysis notebooks](../notebooks/) · [Chart review PDF](../report/checked-charts.pdf) · [Accessibility measurements](11-checks/) · [AI usage](../ai/README.md)

### Reproduce the checks

[CKAN coverage](check_ckan.py) · [Raw data inspection](check_ex04.py) · [ISTAT coverage](../scripts/validate_istat.py) · [Cleaned counts](check_v1.py) · [Merge](../scripts/merge_regional.py) · [Accessibility measurements](../scripts/check_accessibility.py) · [PDF verification](../scripts/check_chart_pdf.py)
