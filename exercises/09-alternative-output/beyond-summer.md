# Beyond Summer: Tourism Across Italian Regions, 2020–2025

**Is tourism in Italy mainly a summer phenomenon, or do some regions maintain tourism throughout the year, including winter?**

This is the full story behind the [short video script](seasons.srt). It uses the project’s existing findings and brings the winter and year-round analyses into the main narrative.

## Italy’s summer peak

When we think about tourism in Italy, we often picture crowded beaches and busy destinations in July and August. But is summer the whole story?

I analysed monthly arrivals and overnight stays from January 2020 to December 2025 across 21 Italian destinations. In the [national time series](../../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png), overnight stays peaked in August in every year. Arrivals peaked in July in 2022 and 2023 and in August in the other years.

Do all regions depend equally on that summer peak?

## Different regions, different seasons

The [regional heatmaps](../../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) show how much of each year’s activity fell in June, July and August. Calabria recorded the highest summer shares for both measures in all six years. In 2024, summer accounted for 59.43% of its arrivals and 72.33% of its nights. Sardegna also had a high summer share of nights at 61.2%. The corresponding shares were 36.3% in Piemonte, 34.8% in Lombardia and 30.5% in Lazio.

A lower summer share leaves more nights for the rest of the year. Are those nights concentrated in another season?

## Five complete winters

I counted overnight stays in December, January and February and divided by all nights from July to June. That keeps each winter together. The winter and summer shares use different twelve-month windows and should not be added together.

Italy recorded **11.49 million winter nights in 2020/21 and 64.86 million in 2024/25**. The [winter share](../../visualisations/matplotlib/italy_winter_nights_and_shares.png) rose from 5.42% to 13.15%. COVID-19 restrictions made 2020/21 an unusually low baseline. Starting in 2022/23, the share rose from 12.41% to 13.15%, a change of only 0.74 percentage points.

January and February 2025 fall after ISTAT expanded accommodation coverage. The effect on Eurostat overnight stays is uncertain.

In the [2024/25 ranking](../../visualisations/matplotlib/regional_winter_share_2024_25.png), seven of the 21 regions exceeded Italy’s 13.15%. Winter accounted for about one in three July–June overnight stays in Valle d’Aosta (33.39%). Trento (29.15%) and Bolzano/Bozen (25.14%) followed. At the other end, the share in Sardegna was about one in forty (2.47%). A strong winter can create a second peak. It still leaves open the question of what happens in the other months.

## How evenly are nights spread across the months?

I compared the variation in monthly overnight stays with each region’s own monthly average. A lower [coefficient of variation](../../visualisations/matplotlib/regional_overnight_cv.png) means a more even spread across the twelve months. It does not imply a higher total number of guests.

**Piemonte had the most even distribution in 2020. Lazio had the most even distribution every year from 2021 to 2025.** In 2024, Lazio’s CV was 0.219, compared with 0.630 in Valle d’Aosta and 1.245 in Calabria.

## What Beyond Summer reveals

The [three regional calendars](../../visualisations/matplotlib/three_tourism_calendars_2024.png) show why a national peak cannot describe every destination. In 2024, Calabria had a sharp summer peak. Valle d’Aosta had busy winter months as well as a summer peak. Lazio received guests more evenly throughout the year.

For planners, these differences matter. Preparing for one summer rush, two busy seasons or a steadier flow across the year calls for different staffing schedules. **Where people stay is only part of the picture. When they stay matters too.**

The figures cover registered accommodation nights, including repeat stays. They cannot establish the purpose of travel or count unique visitors. See the [production note](README.md) and [source register](../../report/sources-and-licences.md).
