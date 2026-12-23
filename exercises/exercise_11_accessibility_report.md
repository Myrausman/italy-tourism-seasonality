# Exercise 11 — Accessibility Check

**Beyond Summer · Tourism Across Italian Regions, 2020–2025**
Data Visualization · 2026/27 · 23 December 2026

**Working draft.** Eight chart exports have been checked. The [tagged chart PDF](../report/checked-charts.pdf) is a review copy. All 24 tick labels on the revised Tableau export meet the 4.5:1 reference. The final project PDF and personal verification are outstanding.

Can readers identify a seasonal peak, compare regions and distinguish years when colours look alike? I checked all eight figures. Chart numbers follow the accessibility review PDF.

- **Six main project visualisations** in presentation order are national trends (1), regional summer shares (2), the Tableau comparison (4), guest residence (3), regional winter shares (6) and three calendars (8).
- **Two supplementary visualisations** cover national winter trends (5) and monthly variation (7). Both remain in Exercise 9.

Original chart files are preserved for comparison. [Exercise 7](exercise_7_visualisation_log.md) covers the earlier experiments.

## What changed

Five Matplotlib figures now have clearer labels or reference lines. All 378 numbers printed on the two revised heatmaps meet the text reference, including in the colour simulations. In the Tableau scatterplot, all six marker colours pass. After the font change, all 24 axis labels pass the 4.5:1 reference. The lowest measured contrast is 12.45:1.

## How I checked the figures

The [course brief](https://elearning.unimib.it/mod/page/view.php?id=1731170) uses 4.5:1 for regular text and 3:1 for large text and essential graphics as reference values. All text here uses 4.5:1. The [Python checker](../scripts/check_accessibility.py) uses Pillow and NumPy to sample exported PNGs. It divides the lighter linear sRGB luminance plus 0.05 by the darker plus 0.05. Decisions use unrounded ratios.

Colorspacious 1.1.2 simulated protanopia, deuteranopia and tritanopia using severity 100 of the corresponding Machado models. Greyscale uses relative luminance. These are simulations of sampled colours. They cannot establish that every overlapping shape is legible to every reader.

- [Contrast pairs](11-checks/contrast.csv) include all 450 original summer heatmap boundaries, the 252 new summer labels, each of the 126 CV labels before and after revision, and the six minimum outlines.
- [Simulated palette](11-checks/simulation.csv) and [pair-by-pair results](11-checks/simulated-pairs.csv) record the original colours and all four simulated conditions. Potential overlaps and optional guides are recorded separately from essential labels.
- [All 126 summer comparisons](11-checks/regional-shares.md) give the percentages and gaps without requiring a tooltip. The [processed tables](../data/processed/README.md) document the sources. The [seasonal checks](../scripts/check_seasons.py) independently recompute the 110 winter results and 126 CVs from archived Eurostat totals.
- [Print figures](../visualisations/checked/) come from [Notebook 05](../notebooks/05_visualizations.ipynb). The two heatmaps use the same increasing blue scale with a gap in the middle tones to keep black and white labels legible. Use numbers to compare close values.

## Chart 1 — Monthly arrivals and nights

**Main PDF** · [Q1 · National peaks](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png)

**Contrast.** Black text on white reaches 21:1 and the #4D4D4D source note reaches 8.45:1. Teal #176075 and rust #AE4822 reach 7.08:1 and 5.60:1 on white, and 5.94:1 and 4.70:1 on the #EBEBEB guides.

**Colour-blind safety.** Both lines remain above 3:1 against white in all four simulations. Separate titles and peak labels identify the measures without colour.

**Short alternative text.** Two line charts show monthly arrivals and overnight stays in Italy from 2020 to 2025.

**Long description.** Overnight stays peaked in August every year. Arrivals peaked in July in 2022 and 2023 and in August otherwise. Both series fell sharply in spring 2020. Compare dates across panels, since each has its own vertical scale.

**Decision.** Retained the original chart. The pale guides (1.19:1 against white) are optional because the axes and peak labels carry the comparison.

## Chart 2 — Regional summer concentration

**Main PDF** · [Q2 and Q3 · Summer concentration](../visualisations/checked/regional_summer_concentration_2020_2025.png) · [Original](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png)

**Contrast.** All 450 adjacent pairs in the original fell below 3:1. The revised chart prints all 252 percentages in black or white. The lowest text contrast is 5.56:1. The axes and source reach 21:1 and 8.45:1 on white.

**Colour-blind safety.** All 252 labels stay above 4.5:1 in each simulation, with a minimum of 4.97:1. Readers can use the numbers and the regional table when shades look alike.

**Short alternative text.** Paired heatmaps show the June–August shares of arrivals and nights for 21 regions over six years.

**Long description.** Calabria ranked first for both measures every year. In 2024, summer accounted for 59.43% of its arrivals and 72.33% of its nights. Lazio’s summer share of nights stayed below 36% across all six years. Cell labels show percentages to one decimal place.

**Decision.** Added bold percentages and adjusted the blue scale to avoid the middle shades that weakened the labels. Compare small differences using the full-precision data.

## Chart 3 — Overnight stays by guest residence

**Main PDF** · [Q4 · Guest residence](../visualisations/checked/overnight_stays_by_residence_2022_2025.png) · [Original](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png)

**Contrast.** On white, #176075 reaches 7.08:1, #AE4822 reaches 5.60:1 and the #808080 mean reaches 3.95:1. The original lines were just 1.26:1 against one another and 1.79:1 and 1.42:1 against the mean.

**Colour-blind safety.** The series remain above 4.5:1 on white across all simulations. Circles and a solid line indicate domestic nights. Squares and dashes indicate foreign nights.

**Short alternative text.** Two lines compare the monthly pattern of domestic and foreign overnight stays in Italy, averaged over 2022–2025.

**Long description.** Foreign nights peaked in July at 1.97 times the average month. Domestic nights peaked in August at 2.65 times their average. Each group has its own baseline, so these indices describe timing rather than total guest numbers.

**Decision.** Added white separation at crossings and direct labels at the July and August peaks. The dotted line marks an average month.

## Chart 4 — Summer arrivals versus overnight stays

**Main PDF** · [Q3 · Comparing summer shares](../visualisations/tableau/summer_concentration_arrivals_vs_nights.png) · [Earlier unequal scales](../visualisations/tableau/history/unequal-axis-ranges.png) · [Original](../visualisations/tableau/history/original.png)

**Contrast.** All six years exceed 3:1 on white and the #F2F2F2 grid. On white, 2020 #1170AA reaches 5.35:1, 2021 #7851A9 5.92:1, 2022 #00756A 5.60:1, 2023 #57606C 6.37:1, 2024 #942A63 7.58:1 and 2025 #C85200 4.50:1. I checked all 12 numbers on each axis separately. Horizontal labels range from 12.45:1 to 16.86:1 and vertical labels from 12.63:1 to 18.42:1. The table gives the lowest result for each axis.

The Python checker sampled the centres of the six legend swatches and confirmed the same colours in the plot. For text, the darkest pixels in each labelled area are best-case samples from the 821 × 711 export. Antialiasing can affect these values. The workbook font settings remain unverified.

| Text | Sample on white (#FFFFFF) | Ratio | 4.5:1 |
| --- | --- | ---: | --- |
| Chart title | #333333 | 12.63:1 | Pass |
| Axis titles | #000000 | 21:1 | Pass |
| Horizontal tick labels | #343434 | 12.45:1 | Pass |
| Vertical tick labels | #333333 | 12.63:1 | Pass |
| Both year keys | #141414 | 18.42:1 | Pass |

| Year and shape | Colour | White #FFFFFF | Grid #F2F2F2 | 3:1 on both |
| --- | --- | ---: | ---: | --- |
| 2020 circle | #1170AA | 5.35:1 | 4.78:1 | Pass |
| 2021 square | #7851A9 | 5.92:1 | 5.29:1 | Pass |
| 2022 plus | #00756A | 5.60:1 | 5.00:1 | Pass |
| 2023 cross | #57606C | 6.37:1 | 5.69:1 | Pass |
| 2024 asterisk | #942A63 | 7.58:1 | 6.77:1 | Pass |
| 2025 diamond | #C85200 | 4.50:1 | 4.02:1 | Pass |

**Colour-blind safety.** All six marker colours remain above 3:1 against white in greyscale and the three colour-vision simulations. The shapes and two year keys help identify years. Use the regional table to resolve overlapping points.

**Short alternative text.** Scatterplot comparing arrivals and overnight stays in June–August as shares of annual totals for 21 Italian regions, 2020–2025.

**Long description.** Each point represents one region and year. Both axes run from 25% to 80%. Summer’s share of nights exceeded its share of arrivals in 123 of 126 cases. The exceptions were Valle d’Aosta in 2020 and 2024 and Lazio in 2025. The count comes from the unrounded data.

**Decision.** I chose the equal-scale export for Q3. The earlier plot spread points farther apart but used different axis ranges. The new 2024 asterisk improves from 2.78:1 to 7.58:1 on white. Both axes now have the same scale and all 126 observations fit. The earlier horizontal labels measured 4.48:1. I retained the darker labels and exported the chart with both axes on white.

## Chart 5 — Five winters in Italy

**Supplementary** · [Seasonal comparison · Five winters](../visualisations/matplotlib/italy_winter_nights_and_shares.png)

**Contrast.** On white, #0B3040 text reaches 13.90:1 and black titles reach 21:1. Teal #176075 and rust #AE4822 bars reach 7.08:1 and 5.60:1. The zero line against bars measures 1.96:1 and 2.48:1.

**Colour-blind safety.** Both bar colours remain above 3:1 on white in every simulation. Separate panels, units and printed values identify the measures.

**Short alternative text.** Two bar charts show Italy’s overnight stays in December–February and their share of July–June stays over five winters.

**Long description.** Winter nights rose from 11.49 million in 2020/21 to 64.86 million in 2024/25. COVID-19 restrictions affected the first winter. The increase in share since 2022/23 was 0.74 percentage points.

**Decision.** Retained the original. The shared starting point and the labels at the bar ends make the zero-line colour unnecessary for reading the values.

## Chart 6 — Regional winter shares in 2024/25

**Main PDF** · [Seasonal comparison · 2024/25](../visualisations/checked/regional_winter_share_2024_25.png) · [Original](../visualisations/matplotlib/regional_winter_share_2024_25.png)

**Contrast.** On white, #0B3040 text and the guide reach 13.90:1. Teal #176075 reaches 7.08:1 and highlighted bars #AE4822 reach 5.60:1. Before revision, the guide sat behind the bars and those colour pairs reached just 1.96:1 and 2.48:1.

**Colour-blind safety.** The bars and guide exceed 3:1 on white in each simulation. Rank, regional names and numeric labels identify the extremes without colour.

**Short alternative text.** Ranked bars compare winter shares for 21 regions. A dashed line marks Italy’s share of 13.15%.

**Long description.** December–February accounted for 33.39% of July–June nights in Valle d’Aosta, 29.15% in Trento and 25.14% in Bolzano/Bozen. Calabria recorded 3.42% and Sardegna 2.47%. The effect of ISTAT’s 2025 coverage expansion on Eurostat nights is uncertain.

**Decision.** Brought the Italy reference line in front of the bars and added a white edge to separate it from each fill. The national share is labelled above the line.

## Chart 7 — Monthly variation in overnight stays

**Supplementary** · [Seasonal comparison · Monthly variation](../visualisations/checked/regional_overnight_cv.png) · [Original](../visualisations/matplotlib/regional_overnight_cv.png)

**Contrast.** In the original, 35 of 126 cell labels fell below 4.5:1. The minimum was 2.87:1. Revised black or white labels reach at least 5.56:1. The six #0B3040 outlines reach at least 7.85:1 against the corresponding fills. Headings and labels reach 13.90:1 on white.

**Colour-blind safety.** All 126 printed values remain above 4.5:1 in every simulation, with a minimum of 4.97:1. The outlined minimum in each column provides an additional cue.

**Short alternative text.** Heatmap of the coefficient of variation of monthly overnight stays for 21 regions from 2020 to 2025. A lower value means a more even spread.

**Long description.** Piemonte had the lowest CV in 2020 (0.695). Lazio led in 2021–2025, reaching 0.163 in 2025. Calabria had the highest CV each year, from 1.636 in 2020 to 1.200 in 2025. The first pandemic year had unusually high variation. CV does not measure total volume.

**Decision.** Replaced the fixed label threshold with a choice based on the fill’s luminance, adjusted the blue scale, made the numbers bold and darkened the outlines.

## Chart 8 — Three tourism calendars in 2024

**Main PDF** · [Seasonal comparison · Monthly profiles](../visualisations/checked/three_tourism_calendars_2024.png) · [Original](../visualisations/matplotlib/three_tourism_calendars_2024.png)

**Contrast.** Against white, #AE4822 reaches 5.60:1, #176075 reaches 7.08:1 and #0B3040 reaches 13.90:1. The #666666 baseline reaches 5.74:1 on white but originally reached only 1.03:1, 1.23:1 and 2.42:1 against the three bars.

**Colour-blind safety.** All three bar colours and the mean line remain above 3:1 against white in all simulations. Each panel names its region and uses the same scale.

**Short alternative text.** Three labelled bar charts compare monthly overnight stays in Calabria, Valle d’Aosta and Lazio in 2024.

**Long description.** Calabria reached 3.86 times its own monthly mean in August. Valle d’Aosta reached 2.29 in August and 1.50 in February. Lazio peaked at 1.32 in July. A value of one is an average month for that region.

**Decision.** Added a white edge around the dashed mean line so readers can follow it across the bars. The caption explains the monthly mean.

## PDF and submission checks

The [file list](11-checks/exports.json) records the exact filenames, SHA-256 digests and short descriptions. The eight review pages were rendered for inspection. Each embedded RGB image matched the corresponding PNG pixel for pixel. All eight short descriptions were present as figure tags. The PDF also includes visible descriptions and links to the regional table.

The [PDF checker](../scripts/check_chart_pdf.py) compares the exported figures and alternative text with the recorded versions. Run these checks from the repository root with Pillow, NumPy, Colorspacious and PyMuPDF installed.

```sh
python scripts/check_seasons.py
python scripts/check_accessibility.py
python scripts/check_chart_pdf.py report/checked-charts.pdf
```

- [x] Retain both year keys, check each axis label, repeat the colour simulations and update the PNG, measurements, export list and review PDF.
- [ ] Personally cross-check the colour pairs with [WebAIM](https://webaim.org/resources/contrastchecker/) and review the descriptions.
- [ ] Include the checked files, figure descriptions, sources and Exercise 11 link in the final submission. Run `python scripts/check_chart_pdf.py path/to/project.pdf --charts 1 2 4 3 6 8` for the six selected figures. Omit `--review` so unresolved flags block approval. Recompression or a changed alt tag requires inspection. Check reading size, reading order and links manually.

**AI use.** Codex assisted with chart critique, the measurement script, draft descriptions and the companion table. The measurements are automated. Personal verification is pending.

**[AI usage · C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda)** — The conversation includes the accessibility draft and automated checks.
