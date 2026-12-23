# Measuring tourism seasonality · Decisions and alternatives

The [revised questions](../README.md#current-research-questions) use national monthly trends for Q1, regional summer shares for Q2–Q3 and national monthly overnight indices by residence for Q4. The original numbering below records the earlier design. Regional profiles, winter and evenness remain supplementary. See [Exercise 8](../exercises/08-research-questions.pdf).

## Decisions recorded on 16 December 2026

| Decision | Choice for the original four research questions |
| --- | --- |
| Study period | 2020–2025, with a separate 2022–2025 comparison using the same definitions |
| Summer share | Separate June–August shares of annual guest arrivals and annual nights for Q1 |
| Coastal cases | Compare Lombardia with Liguria and Puglia individually |
| Winter | Continuous December–February seasons, with shares based on July–June nights |
| Evenness | Coefficient of variation (CV) of monthly overnight stays from January through December of each year |

The alternatives below document the reasoning behind these choices. The [data trail](data-trail.md) maps each question to its draft analysis table.

## What the files support

Use `OBS_VALUE` for nights spent in the covered accommodation categories (`nace_r2=I551-I553`, `unit=NR`). A longer stay contributes more nights. The files cannot measure unique visitors, spending or how much the regional economy relies on tourism.

- [Regional CSV](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) · Use the 21 `geo` codes separately, including Bolzano/Bozen and Trento. Combine the reporting year in `TIME_PERIOD` with `month` (`M01`–`M12`). The reporting frequency is `A`.
- [National CSV](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) · Use the published Italy series (`geo=IT`) for RQ3. Here `freq=M` and `TIME_PERIOD` already contains year and month.
- For all visitors, select `c_resid=TOTAL` once. The two components, `DOM` and `FOR`, refer to residence. They can support separate checks using each group's own denominator. Adding them to `TOTAL` would double count nights.
- The [exploration notebook](../notebooks/01_initial_exploration.ipynb) checks coverage, flags and consistency. The [source notes](../report/about-the-data.md) describe limits on comparability. Use the same Eurostat definition for all regions.

For RQ1, RQ2 and RQ4, a year means January–December for a single destination. Calculate each indicator separately by year first. Require all twelve months and a positive annual total for shares or relative measures. If a future extract fails these checks, flag the affected year and leave the measure undefined. Retain recorded zeros.

## RQ1 · How does summer concentration compare across regions for arrivals and nights?

| Candidate | What it measures | Limitation |
| --- | --- | --- |
| **Summer arrivals share** · 100 × June–August arrivals / annual arrivals | When guests check in at reporting establishments. | Repeat check-ins count again. Visits to friends without a recorded accommodation stay are outside the series. |
| **Summer share** · 100 × June–August nights / annual nights | Percentage of a region’s own annual nights occurring in summer. Comparable across differently sized regions. | Can rise when nights outside summer fall, even if summer volume is unchanged. |
| Summer nights · June + July + August | Scale of summer demand in the covered accommodation. | Large destinations can lead even with fairly even demand across the year. |
| Daily summer intensity ratio · mean nights per day in June–August / mean nights per day in the other nine months | How much busier an average summer day is relative to the rest of the year. Accounts for month length. | Less intuitive than a share. A very small denominator makes the ratio unstable, and zero makes it undefined. |

**Selected measures.** Compare both shares side by side. The original nights-only question combined the timing of check-ins with the duration of stays. Maira chose to add arrivals to distinguish these effects. Nights per arrival can help explain differences, but stays crossing a season boundary complicate interpretation. Multiplying that ratio by the arrivals used to calculate it gives back the original nights by construction. If one ranking is needed, use the median of each region’s annual shares and retain the yearly values to reveal unstable ranks. A pooled share would give busier years more weight.

**COVID sensitivity.** Restrictions concentrated outside June–August could increase summer’s percentage through a smaller annual denominator. Check whether the ordering changes when 2020–2021 are excluded.

## RQ2 · How does Lombardia compare with Liguria and Puglia?

| Candidate | What it measures | Limitation |
| --- | --- | --- |
| **Monthly profile** · 100 × monthly nights / that region’s annual nights | The timing and size of peaks within each region. Each complete profile sums to 100%. | Conceals differences in total volume. Longer months can account for more nights. |
| Monthly gap · Lombardia’s monthly share minus the comparator’s share, in percentage points | Which months contribute relatively more or less in Lombardia. Compare the same month and year. | A gap alone hides the two underlying shares. The twelve gaps sum to zero. |
| Daily intensity index · 100 × monthly nights per day / annual nights per day | Whether an average day in the month is above or below the region’s annual daily average. | Answers a daily-intensity question. The twelve indices do not form a percentage distribution. |

**Selected measure.** Compare all twelve monthly shares for Lombardia (`ITC4`) and each selected region separately. For a single typical profile, take the arithmetic mean of each month's shares across the same complete years. This gives years equal weight and preserves a 100% profile. Keep the individual years available because peaks can move.

**Selected cases.** Lombardia (`ITC4`) is compared separately with Liguria (`ITC3`) and Puglia (`ITF4`). These cases were selected before calculating the indicators. The extracts have no coastal flag. The figures include inland stays in each region, so the comparisons cannot isolate beach tourism or represent all coastal regions.

**COVID sensitivity.** A shift in the domestic and international mix can change the combined profile. Compare the same years across regions. If a gap changes materially, inspect the separate residence profiles before attributing it to geography.

## RQ3 · How did winter tourism change nationally and regionally?

Use continuous December–February seasons for Italy and all 21 NUTS 2 units. Winter 2020/21 means December 2020 plus January and February 2021. For example, the winter 2020/21 share divides those three months’ nights by all nights from July 2020 through June 2021 and multiplies by 100. This keeps the entire winter inside one reporting year. Require all twelve months and a positive denominator.

| Window | Winter numerator and matching denominator | Trade-off |
| --- | --- | --- |
| **Continuous winter ending in year Y** | December of Y−1 plus January and February of Y. Divide by nights from July of Y−1 through June of Y and multiply by 100. | Five complete winters, 2020/21 through 2024/25. The denominator is a July–June year and differs from RQ1. |
| Calendar-year winter months (alternative considered) | January, February and December of Y divided by January–December of Y. | Six observations, 2020–2025. Combines parts of two winter seasons. Particularly difficult to interpret in 2020. |

Only complete winters enter the comparison. The full window contains five winters (2020/21–2024/25). The shorter window contains three (2022/23–2024/25), because December 2021 falls outside it. January–February 2020 and December 2025 remain available for calendar-year questions. Neither endpoint forms a complete winter within the archive.

| Candidate | What it measures | Limitation |
| --- | --- | --- |
| **Winter nights** · sum of the three monthly counts | Absolute scale of winter demand at each destination. | Reflects destination size, overall tourism growth and the extra day in leap-year February. |
| **Winter share** · 100 × winter nights / nights in the matching twelve-month window | Whether winter gained importance within the year. | Can fall even when winter nights rise if the rest of the year grows faster. |
| Percentage change · 100 × (later winter nights − earlier winter nights) / earlier winter nights | Relative growth between two specified winters. | A depressed baseline can exaggerate growth. Undefined with a zero baseline. |

**Selected measures.** Report both nights and share for each season. Express changes in share in percentage points. Use Italy's published counts for its share. An unweighted average of regional shares would give each destination the same influence regardless of volume.

**COVID sensitivity.** Show all five winters in sequence. Check the direction of change again for 2022/23–2024/25. A rebound from 2020/21 alone is weak evidence of a persistent change. These data describe winter stays across accommodation types and cannot identify ski trips.

## RQ4 · Which regions have the most evenly distributed overnight stays?

| Candidate | What it measures | Limitation |
| --- | --- | --- |
| **Coefficient of variation (CV)** · population standard deviation of the twelve monthly counts / their mean | Relative spread across all months. Lower values mean a more even distribution. Use the population formula because the twelve months constitute the full year. | Sensitive to exceptional months. Two regions can have identical CVs with peaks in different seasons. |
| Top-three-month share · 100 × nights in the three busiest months / annual nights | Concentration in the busiest months, wherever they fall. | Ignores how the remaining nine months are distributed. The months can be nonconsecutive. |
| Peak-to-trough ratio · highest monthly count / lowest monthly count | How far the busiest and quietest months are apart in relative terms. | Uses only two months. A near-zero minimum dominates the result and a zero minimum makes it undefined. |

**Selected measure.** Calculate the CV separately for each region and year using all twelve monthly counts. A lower CV means more even monthly totals. For a multi-year ranking, the median annual CV is an option for review. Calculating CV after averaging monthly profiles could hide peaks that shift between years. If “even” means equal activity per day, compare the CV of twelve monthly daily averages as a sensitivity check, accounting for leap years.

**COVID sensitivity.** A temporary closure can create an extreme trough. Compare annual CVs and rankings with and without 2020–2021. A low summer share alone could reflect a strong winter peak.

## Comparing periods

Apply the same definitions to both windows. Report whether rankings or interpretations change when the first two years are excluded. The windows overlap, so this is a sensitivity check. It cannot establish when pandemic disruption ended.

[ISTAT’s 2021 statistical yearbook, tourism chapter](https://www.istat.it/storage/ASI/2021/ASI_2021.pdf#page=689) provides context on travel restrictions and shifts in the timing of stays in 2020. The effects discussed here are possible mechanisms to check. The archived Eurostat series starts in 2020, so it cannot establish a pre-pandemic baseline or isolate the causal effect of COVID-19.

## Notebook 04

[Calculating indicators and analysing tourism seasonality](../notebooks/04_indicators_and_analysis.ipynb) builds on the descriptive analysis in Notebook 03. The following decisions were applied on 20 December 2026.

### Monthly patterns and summer concentration

The national series sums the 21 regions separately for each residence group. August recorded the most nights in all six years. In 2022 and 2023 arrivals peaked in July, so the timing of check-ins alone would place the peak in overnight demand a month early. A stay can cross a month boundary, and the sources cannot link a guest’s arrival with their individual nights.

For Q2 and Q3, the two heatmaps use the same scale and regional ordering. From 2022 through 2025, Calabria and Sardegna recorded over 60% of annual nights in June–August every year. Lazio remained below 34% throughout those years.

### Comparing the shape of the year

For the supplementary regional comparison, the monthly index equals the monthly count divided by the twelve-month mean for the same region, year, measure and residence group. It is equivalent to multiplying the original monthly percentage by 12 and dividing by 100. An index of 1 represents an average month. A value of 1.5 means activity was 50% above that region’s own monthly mean.

Lombardia, Liguria and Puglia illustrate progressively stronger summer concentration. Each year contributes equally to the mean index for each calendar month.

| Mean index for nights, 2022–2025 | January | August |
| --- | ---: | ---: |
| Lombardia | 0.59 | 1.56 |
| Liguria | 0.37 | 2.25 |
| Puglia | 0.16 | 3.22 |

Puglia’s August peak was stronger relative to its own baseline. Comparing the absolute number of nights in Puglia and Lombardia requires the original counts.

For the supplementary evenness comparison, the population standard deviation of the twelve monthly indices equals the annual CV of the counts. A lower CV means a more even distribution across months. It does not imply greater volume, better performance or a longer tourist season. Month length is unadjusted. Piemonte had the lowest nights CV in 2020 and Lazio in 2021–2025. The [coverage sensitivity check](data-trail.md#including-2025) compares means of annual CVs, preserving variation within each year.

### Residence and seasonal demand

Residence share divides a group’s count by the corresponding total for the same period. Summer share divides its June–August count by that group’s annual count. The analysis uses `TOTAL` alone for overall demand and keeps `DOM` and `FOR` separate for comparisons.

In the 2022–2025 national profiles, domestic nights peaked in August and foreign nights peaked in July. The supplementary regional comparison shows a different pattern across destinations. In Puglia, the mean summer share was 69.9% of domestic nights and 46.5% of foreign nights. In Piemonte the corresponding shares were approximately 32% and 43%.
