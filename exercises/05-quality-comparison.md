# How reliable are Italy's tourism figures?

Maira Usman · Data Visualization 2026/27 · University of Milano-Bicocca

Exercise 5 · [PDF report](05-quality-comparison.pdf)

**Summary**

I wanted to know how much confidence I could place in the summer shares for the 21 areas. A file can contain every month and still miss accommodation providers. I use ISTAT’s assessment to interpret who is covered in the arrivals survey and Eurostat’s to understand how monthly nights are validated. I need both because my question compares two measures.

## 1. Introduction

My project, Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025), uses monthly regional tourist arrivals from ISTAT and monthly overnight stays from Eurostat. The regional data cover 21 Italian geographical areas from January 2020 to December 2025.

In Exercise 4, I checked for missing observations and duplicate records, verified geographical mappings and compared regional overnight stays with national totals.

In this exercise, I compare how ISTAT and Eurostat collect, validate and assess their tourism statistics. My aim is to understand how far I can rely on these figures to analyse tourism seasonality and which limitations affect my interpretation of the results.

## 2. ISTAT's quality assessment

ISTAT has worked systematically on statistical quality since the 1990s. In 2020, it established a Quality Committee and appointed a Quality Manager to coordinate its quality activities. In 2021, it adopted a policy aligned with the European quality framework, including the European Statistics Code of Practice (4).

The monthly survey of guest arrivals and overnight stays in accommodation establishments forms part of Italy's National Statistical Programme (IST-00139) and follows EU tourism legislation. I use its regional arrivals series (122_54_DF_DCSC_TUR_3). ISTAT's quality sheet covers 2023 and was published on 7 November 2024 (1).

### Data collection and coverage

ISTAT conducts a total survey, aiming to include every eligible establishment. Coverage depends on the accuracy of the register. An establishment that has closed but remains on the list can cause over-coverage. A newly opened establishment missing from the list can cause under-coverage.

ISTAT reported average over-coverage of 0.00% in 2023. This rate cannot tell me how many eligible establishments the register omitted.

### Non-response and data validation

Non-response occurs when ISTAT cannot obtain information from an eligible reporting unit. It explains the survey's purpose and confidentiality safeguards, monitors returns and follows up by email and telephone. Average total non-response was 0.00% in 2023.

During processing, ISTAT examines the distributions of individual variables and their joint distributions. This helps identify unusual values and combinations that may indicate processing errors.

### Timeliness and comparability

ISTAT releases tourism figures monthly. In 2023, the average time to transmit data to Eurostat and the average time to release provisional figures were both 44.58 days.

The 2023 quality sheet lists comparable series from January 1997 for arrivals, overnight stays and average stays in hotel and non-hotel accommodation. This historical record supports trend analysis, but I still need to check for later changes in coverage, particularly in 2025.

## 3. Eurostat's quality assessment

Eurostat publishes accommodation statistics compiled by EU Member States (2). I use two monthly series for Italy, regional overnight stays (tour_occ_nin2m) and national overnight stays (tour_occ_nim).

### Accuracy and coverage

Most Member States use census surveys, which minimise sampling error. A census can still miss eligible establishments if the register used for collection is incomplete. Eurostat identifies small establishments as particularly vulnerable to under-coverage.

### Data compilation and calculation of totals

After receiving national data, Eurostat performs quality control and validation before publication. It regularly evaluates completeness and compliance with transmission deadlines. It also checks unusual changes in the data and may ask the reporting country to explain or confirm large variations. In addition, it compares annual data with monthly data to assess consistency (2).

Eurostat calculates some totals directly. It adds nights spent by residents and non-residents and combines three accommodation categories (I551, I552 and I553) to obtain the overall accommodation total.

In my Italian data, DOM represents guests living in Italy and FOR represents guests living abroad. Their overnight stays add up to TOTAL. I use TOTAL alone for the summer shares because adding all three rows would count every night twice.

### Data sources and timeliness

Most countries draw samples or conduct censuses using business registers. Some collect information from travellers through visitor or border surveys. Eurostat publishes monthly and annual statistics. Countries must transmit monthly figures within six weeks of month-end and annual figures within six months of year-end.

Although the regional series contains observations for individual months, Member States transmit these regional monthly figures to Eurostat once per year. This distinction is important when interpreting the frequency of data transmission and publication (2).

### Geographical and temporal comparability

National size thresholds can exclude smaller establishments in some countries. Changes in statistical definitions or in the NUTS classification of regions can also interrupt a time series. For my comparison of 21 Italian areas, matching geographical codes alone cannot establish that the boundaries stayed the same throughout 2020–2025.

## 4. Comparison of ISTAT and Eurostat

ISTAT (1) focuses on how Italy collects and checks survey responses. It follows up with non-respondents and examines distributions for unusual combinations of values. Eurostat (2) explains how it compiles national submissions, calculates totals and checks consistency across reporting periods.

Both publishers identify gaps in coverage as a risk. ISTAT examines both erroneous inclusions and omissions. Eurostat highlights how small establishments can be missing from registers or excluded by national size thresholds.

For my analysis, ISTAT's documentation helps me assess how far back I can compare regional arrivals. Eurostat's guidance on changes to NUTS classifications helps me identify potential breaks in regional overnight-stay series. Together, these assessments help me understand whether the two measures cover comparable areas and periods.

## 5. Which quality assessment fits my project best?

I use both assessments because my research question compares two measures of seasonality. I want to know whether the same Italian regions have the highest summer shares of arrivals and overnight stays.

ISTAT (1) is the better fit for regional arrivals. Its survey documentation helps me assess which establishments are included, how ISTAT handles non-response and how it checks the figures before publication.

Eurostat (2) is the better fit for overnight stays. It explains how the published totals are compiled and which changes can affect comparisons across regions and years. Together, the two assessments help me judge whether differences in summer shares could reflect how each series was produced.

## 6. Data limitations and implications for my project

### What my checks establish

In [Exercise 4](04-cleaning-report.md), I found no missing observations or duplicate keys across 9,288 records. I verified the geographical mappings for all 21 destinations. Regional overnight stays matched Italy's national figures in all 216 comparisons across 72 months and three residence groups.

These results confirm the internal consistency of the cleaned data. They cannot rule out measurement or reporting errors. For example, an establishment omitted from both regional and national counts would leave the totals in agreement.

### The change in coverage in January 2025

ISTAT expanded its coverage of holiday dwellings to include certain short-term or tourist rentals run on a non-business basis (3). I cannot isolate their contribution in the combined figures. Changes in arrivals between 2024 and 2025 may therefore reflect both tourism activity and wider coverage.

The effect on seasonality is also uncertain. If the newly included establishments have a different seasonal pattern from previously covered accommodation, their inclusion could affect the calculated summer share. However, the available data do not allow me to measure this effect separately.

The archived Eurostat files do not establish whether overnight stays reflect the same change. I therefore flag 2025 when comparing the two measures. Both study periods, 2020–2025 and 2022–2025, include the break.

### Geographical and temporal comparability

National collection thresholds can limit comparisons across countries. For my analysis within Italy, changes in NUTS boundaries are more directly relevant.

For this project, I checked that the ISTAT and Eurostat codes refer to the intended 21 geographical destinations. This verifies the geographical correspondence between the datasets, but it does not by itself establish that the NUTS boundaries and statistical coverage remained unchanged throughout the entire study period.

## Sources

1. [ISTAT · Movimento dei clienti negli esercizi ricettivi](https://www.istat.it/scheda-qualita/movimento-dei-clienti-negli-esercizi-ricettivi-2/) — 2023 quality sheet, published 7 November 2024. Survey design, accuracy, timeliness and comparability.

2. [Eurostat · Occupancy of tourist accommodation establishments](https://ec.europa.eu/eurostat/cache/metadata/en/tour_occ_esms.htm) — Reference metadata, sections 3.6, 13.1, 15 and 18.1–18.5.

3. [ISTAT · Monthly tourism dataflow 122_54_DF_DCSC_TUR_3](https://esploradati.istat.it/SDMXWS/rest/dataflow/IT1/122_54_DF_DCSC_TUR_3/1.0?references=all) — Dataflow description, January 2025 coverage change. [Archived metadata](../data/raw/istat/2026-12-17/metadata.xml).

4. [ISTAT · Quality](https://www.istat.it/en/about-istat/activities/quality/) — Quality policy and European framework. [2021 progress report](https://www.istat.it/wp-content/uploads/2024/01/CoC-progress-report2021_IT-final.pdf#page=2) — Quality Committee and Quality Manager.
