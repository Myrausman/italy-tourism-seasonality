# Exercise 11 — Accessibility Check

**Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)**

Data Visualization — A.A. 2026/27 · Mandatory exercise

**In progress.** The four figures selected for the project PDF have automated measurements and draft alternative text. Personal verification, a revised Tableau export and a check at the final PDF size remain open.

## Purpose and method

Can a reader identify the peaks, compare regions and distinguish years without relying on colour or a tooltip? I used the three Matplotlib figures from the [working draft](https://docs.google.com/document/d/1O0NUhvayaD1aNUmsYFWlI8zUA0Da2tWlRLM5zJWvGzs/edit?usp=sharing) and selected Tableau Cloud for the final scatterplot. The [RAWGraphs version](exercise_7_visualisation_log.md) remains an earlier experiment. The additional winter and variation graphics belong to Exercise 9. Any added PDF figures will need equivalent checks.

The [course brief](https://elearning.unimib.it/mod/page/view.php?id=1731170) uses WCAG contrast ratios as references. The checks use 4.5:1 for regular text and 3:1 for large text and essential graphics. All text here uses the stricter reference. Ratios are shown to two decimals and assessed before rounding.

- **Contrast checker.** A [Python script](../scripts/check_accessibility.py) uses Pillow and NumPy to sample the exported PNGs and calculate relative luminance in linear sRGB. It divides the lighter luminance plus 0.05 by the darker plus 0.05. [All measured pairs](11-checks/contrast.csv) include the 450 horizontal and vertical heatmap boundaries.
- **Colour vision.** Colorspacious 1.1.2 simulated protanopia, deuteranopia and tritanopia using severity 100 of the corresponding Machado models. A separate greyscale check uses relative luminance. These [palette simulations](11-checks/simulation.csv) test sampled colours. They cannot establish whether a reader can resolve every overlapping symbol at print size.
- **Reproduction.** With Pillow, NumPy and Colorspacious installed, run `python scripts/check_accessibility.py` from the repository root. Recheck sampling positions after changing chart layouts. For a personal cross-check, enter the listed pairs in the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).

## Chart 1 — Summer Concentration: Arrivals vs Overnight Stays (2020–2025)

### 1. The chart

[Tableau Cloud scatterplot](../visualisations/tableau/summer_concentration_arrivals_vs_nights.png) · [Regional data](../data/processed/regional_summer.csv) · Q3

![Summer shares of arrivals and nights rise together across 126 region-years. The share of nights was higher in 123 cases.](../visualisations/tableau/summer_concentration_arrivals_vs_nights.png)

Each point represents one of 21 Italian regions in one year. The horizontal axis spans 25–70% of arrivals and the vertical axis spans 25–85% of overnight stays. Year appears in both shape and colour keys.

### 2. Contrast

The Python checker sampled the centres of the six legend swatches and confirmed the same colours in the plot. For text, the darkest pixels in each labelled area are best-case samples from the 821 × 711 export. Antialiasing can affect these values. The workbook font settings remain unverified.

| Text | Sample on white (#FFFFFF) | Ratio | 4.5:1 |
| --- | --- | ---: | --- |
| Title and axis titles | #333333 | 12.63:1 | Pass |
| Horizontal tick labels | #7C7C7C | 4.17:1 | Below |
| Vertical tick labels | #727272 | 4.81:1 | Pass |
| Both year keys | #434343 | 9.89:1 | Pass |

| Year and shape | Colour | White #FFFFFF | Grid #F2F2F2 | 3:1 on both |
| --- | --- | ---: | ---: | --- |
| 2020 circle | #1170AA | 5.35:1 | 4.78:1 | Pass |
| 2021 square | #FC7D0B | 2.60:1 | 2.32:1 | Below |
| 2022 plus | #A3ACB9 | 2.29:1 | 2.05:1 | Below |
| 2023 cross | #57606C | 6.37:1 | 5.69:1 | Pass |
| 2024 asterisk | #5FA2CE | 2.78:1 | 2.49:1 | Below |
| 2025 diamond | #C85200 | 4.50:1 | 4.02:1 | Pass |

### 3. Colour-blind safety

The six shapes provide a second cue without a red–green distinction. The black shape key reaches 21:1 on white. In the protanopia simulation, 2022 and 2024 remained below 3:1 on white. In deuteranopia, tritanopia and greyscale, 2021 also fell below. Overlapping plus signs and asterisks are particularly hard to separate.

### 4. Alternative text

**Short text.** Summer shares of arrivals and nights rise together across 126 region-years. The share of nights was higher in 123 cases.

**Long description.** The plot covers June–August shares of calendar-year totals in 2020–2025. Points run from the lower left to the upper right. The two axes have different ranges, so the count comes from the unrounded data. The three exceptions were Valle d’Aosta in 2020 and 2024 and Lazio in 2025. The [year-by-year table](11-checks/regional-shares.md) gives both percentages and the gap for every point.

### 5. Changes after the check

I added the table because the exported PNG has no interactive tooltip. The original Tableau export is preserved. In Tableau, darken the horizontal tick labels and the three weak series, retain the shapes and test larger symbols in the dense central cluster. Re-export and repeat the measurements before placing the figure in the PDF.

## Chart 2 — Monthly tourism in Italy, 2020–2025

### 1. The chart

[Matplotlib national trends](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) · [Monthly totals](../data/processed/national_monthly.csv) · Q1

### 2. Contrast

| Element | Foreground | Background | Python ratio | Reference | Result |
| --- | --- | --- | ---: | ---: | --- |
| Text and peak labels | #000000 | #FFFFFF | 21.00:1 | 4.5:1 | Pass |
| Source | #4D4D4D | #FFFFFF | 8.45:1 | 4.5:1 | Pass |
| Arrivals | #176075 | #FFFFFF | 7.08:1 | 3:1 | Pass |
| Overnight stays | #AE4822 | #FFFFFF | 5.60:1 | 3:1 | Pass |
| Arrivals over guide | #176075 | #EBEBEB | 5.94:1 | 3:1 | Pass |
| Nights over guide | #AE4822 | #EBEBEB | 4.70:1 | 3:1 | Pass |
| Guide | #EBEBEB | #FFFFFF | 1.19:1 | 3:1 | Below, optional |

### 3. Colour-blind safety

Both lines exceeded 3:1 against white in all three simulations and greyscale. Separate titled panels identify the measures. Month annotations identify the peaks even in monochrome.

### 4. Alternative text

**Short text.** Overnight stays peaked in August every year from 2020 to 2025. Arrivals peaked in July in 2022 and 2023 and in August otherwise.

**Long description.** Both monthly series fell sharply in spring 2020 and recovered over subsequent summers. The panels share a time axis and have separate vertical scales in millions. Compare peak dates across panels and heights within each panel.

### 5. Changes after the check

I kept the faint horizontal guides because the labelled axes and peak months carry the information independently. The final PDF check should include the small source line.

## Chart 3 — Share of annual tourism in June–August, 2020–2025

### 1. The chart

[Matplotlib regional heatmaps](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) · [Regional percentages](11-checks/regional-shares.md) · Q2 and Q3

### 2. Contrast

| Element | Colour pair | Python ratio | Reference | Result |
| --- | --- | ---: | ---: | --- |
| Labels on white | #000000 / #FFFFFF | 21.00:1 | 4.5:1 | Pass |
| Source on white | #4D4D4D / #FFFFFF | 8.45:1 | 4.5:1 | Pass |
| Sardegna and Marche, arrivals in 2020 | #2C7CBB / #2C7CBB | 1.00:1 | 3:1 | Below |
| Valle d’Aosta, nights in 2021 and 2022 | #2B7BBA / #A6CDE3 | 2.68:1 | 3:1 | Below |

Each panel has 105 horizontal and 120 vertical comparisons. The two examples show the lowest and highest ratios across both panels. All 450 adjacent pairs fell below 3:1.

### 3. Colour-blind safety

The single blue scale avoids red–green comparisons. All 450 pairs stayed below 3:1 in every simulation and greyscale. Row and column labels identify place and year, but readers cannot recover precise percentages from shade alone.

### 4. Alternative text

**Short text.** Calabria had the highest June–August shares of arrivals and overnight stays in every year from 2020 through 2025.

**Long description.** Two heatmaps show the same 21 regions in rows and six years in columns. Darker blue means a higher share on a common 25–80% scale. Calabria’s share of overnight stays exceeded 70% each summer. Lazio’s stayed below 36%. In 2024 Calabria recorded 59.43% of arrivals and 72.33% of nights in summer.

### 5. Changes after the check

I kept the continuous scale for broad patterns and added a [readable table of all 126 comparisons](11-checks/regional-shares.md). Link it beside the chart in the PDF and state the main comparison in the caption. The table supplies the exact comparison when adjacent shades look alike.

## Chart 4 — Overnight stays in Italy by guest residence, 2022–2025

### 1. The chart

[Matplotlib monthly profiles](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) · [Monthly indices](../data/processed/residence_indices_2022_2025.csv) · Q4

### 2. Contrast

| Element | Colour pair | Python ratio | Reference | Result |
| --- | --- | ---: | ---: | --- |
| Labels on white | #000000 / #FFFFFF | 21.00:1 | 4.5:1 | Pass |
| Source on white | #4D4D4D / #FFFFFF | 8.45:1 | 4.5:1 | Pass |
| Domestic on white | #176075 / #FFFFFF | 7.08:1 | 3:1 | Pass |
| Foreign on white | #AE4822 / #FFFFFF | 5.60:1 | 3:1 | Pass |
| Dotted mean on white | #808080 / #FFFFFF | 3.95:1 | 3:1 | Pass |
| Domestic against foreign | #176075 / #AE4822 | 1.26:1 | 3:1 | Below |
| Domestic against mean | #176075 / #808080 | 1.79:1 | 3:1 | Below |
| Foreign against mean | #AE4822 / #808080 | 1.42:1 | 3:1 | Below |

### 3. Colour-blind safety

Both lines passed against white in every simulation. Between the two series the ratios were 1.07:1 for protanopia, 1.51:1 for deuteranopia, 1.18:1 for tritanopia and 1.28:1 in greyscale. The domestic series uses circles and a solid line. The foreign series uses squares and a dashed line. The horizontal reference is dotted.

### 4. Alternative text

**Short text.** Foreign overnight stays peaked in July at 1.97 times the average month. Domestic stays peaked in August at 2.65 times the average month.

**Long description.** Each group has its own monthly average of one. The lines average the monthly indices for 2022–2025. In September, foreign nights remained 54% above their average and domestic nights 10% above theirs. The indices describe seasonal timing. They cannot compare guest totals.

### 5. Changes after the check

I retained the different marker shapes and line styles and linked the monthly values. Check that the dash pattern and markers remain visible at crossings in the PDF. If they merge, label the two peaks directly and retest the revised export.

## Before submission

- [ ] Personally verify the contrast pairs with a checker and review the alternative text against the figures.
- [ ] Replace the Tableau PNG after correcting the weak colours and tick labels. Rerun the script and update this report.
- [ ] Attach the alternative text to each figure in the project PDF, include the table link, check at reading size and link this report in Section 8.

**AI use.** Codex assisted with chart critique, the measurement script, draft descriptions and the companion table. The measurements are automated. Personal verification is pending.

**[AI usage · C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda)** — The conversation includes the accessibility draft and automated checks.
