# Exercise 9 · Beyond Summer

## Beyond Summer · Tourism Across Italian Regions, 2020–2025

**Is tourism in Italy mainly a summer phenomenon, or do some regions maintain tourism throughout the year, including winter?**

I watched the final local video `beyond-summer-seasons.mp4` (90 seconds, 1920 × 1080). The [full story](beyond-summer.md) and [captions](seasons.srt) describe this version. For audio alone, open the local file `beyond-summer-seasons.m4a`. The video and production files stay on the author’s computer. No voice recordings or narrated videos are tracked in Git.

For tourism planners, the timing of overnight demand can affect how they schedule staff and services. The national chart introduces the summer peak. The seasonal comparisons then show why the same staffing schedule may not fit every region.

| Time | Picture and finding |
| --- | --- |
| 0–14 s | [National peaks](../../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) show August leading for nights in all six years. |
| 14–32 s | [Regional summer shares](../../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) contrast Calabria and Sardegna with Piemonte, Lombardia and Lazio. |
| 32–55 s | [Five complete winters](../../visualisations/matplotlib/italy_winter_nights_and_shares.png) show the national trend. The [2024/25 ranking](../../visualisations/matplotlib/regional_winter_share_2024_25.png) compares all 21 regions and highlights Valle d’Aosta and Sardegna. |
| 55–77 s | The [CV chart](../../visualisations/matplotlib/regional_overnight_cv.png) identifies Piemonte in 2020 and Lazio in 2021–2025 as the regions with the most even spread of nights. |
| 77–90 s | [Three regional calendars](../../visualisations/matplotlib/three_tourism_calendars_2024.png) compare a sharp summer peak, two busy seasons and steadier monthly activity. |

[Notebook 04](../../notebooks/04_indicators_and_analysis.ipynb) calculates the indicators. [Notebook 05](../../notebooks/05_visualizations.ipynb) draws the six figures. Winter share divides December–February nights by all July–June overnight stays. COVID-19 restrictions affected 2020/21. January and February 2025 follow ISTAT’s accommodation coverage expansion, whose effect on Eurostat overnight stays is uncertain. A low CV indicates less variation across months and says nothing about total volume. Use `python3 scripts/check_seasons.py` from the repository root to verify the two new tables. In the local folder `pieces/seasons/`, `bash render.sh --visuals-only` rebuilds the pictures with animate-pls. A full mix also requires the private takes, the local voice environment and the previous instrumental score. The credits identify Codex, animate-pls and VoxCPM2. The first sentence comes directly from my recording. VoxCPM2 generated the remaining narration locally from the same sample. The local production files include the animation source, the recorder and the review notes. Rebuilding the animation requires those files.

## Selected frames

| Time | Still | What to look for |
| --- | --- | --- |
| 00:40 | [National winter trend](stills/season-40.jpg) | The first winter coincided with COVID-19 restrictions. |
| 00:52 | [Regional winter shares](stills/season-52.jpg) | Valle d’Aosta and Sardegna sit at opposite ends of the ranking. |
| 01:13 | [Monthly variation](stills/season-73.jpg) | The lowest CV identifies the most even spread of nights each year. |
| 01:24 | [Three calendars](stills/season-84.jpg) | Calabria, Valle d’Aosta and Lazio illustrate three seasonal patterns. |

## Sources and production

ISTAT arrivals (CC BY 4.0) and Eurostat overnight stays (Eurostat statistical data reuse policy). The project aggregates and compares published counts. Eurostat bears no responsibility for these changes. See [source tables and terms](../../report/sources-and-licences.md).

© 2026 Maira Usman. The original contributions to the video `beyond-summer-seasons.mp4`, story, captions and stills are licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). See the [project licence](../../LICENSE.md) for exclusions.

Codex (GPT-6) assisted with the script, captions, animation and music using [animate-pls](https://github.com/samadpls/animate-pls), Chromium and FFmpeg. At my request, VoxCPM2 generated the narration after the opening from my own sample. Automatic transcription helped check the takes. Personal review of pronunciation and voice similarity is pending.

**[AI usage · C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda)** — The conversation covers the storyboard, seasonal charts and local narration.
