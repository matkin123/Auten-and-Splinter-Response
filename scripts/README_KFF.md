# Refreshing KFF Employer Health Benefits Survey data

KFF doesn't publish the EHBS family-premium series as a downloadable CSV — the
historical numbers are scattered across annual report PDFs and a single
interactive graphing tool. The values shipped in this repo
(`data/raw/kff_family_premium.csv`) are correct as of the **2025 EHBS** release
(October 2025) and cover 1988–2025.

## To update with a new annual survey release

Each fall, KFF publishes the year's EHBS. To bring the file up to date:

1. Open the most recent EHBS:
   <https://www.kff.org/series/employer-health-benefits-survey/>
2. In the *Summary of Findings*, find the headline "average annual premium for
   family coverage" — for example, *"Annual premiums for employer-sponsored
   family health coverage reached $XX,XXX this year, up Y% from last year."*
3. Append a row to `data/raw/kff_family_premium.csv`:
   ```
   2026,28012
   ```

## To verify the historical series we ship

The values 1999–2025 come directly from the annual EHBS reports. Key benchmarks
(easy to cross-check):

| Year | Family premium | Source                               |
| ---- | -------------- | ------------------------------------ |
| 1999 |  $5,791        | 1999 EHBS (KFF/HRET launch year)     |
| 2005 | $10,880        | 2015 EHBS, retrospective comparisons |
| 2010 | $13,770        | 2020 EHBS, retrospective             |
| 2015 | $17,545        | 2015 EHBS                            |
| 2019 | $20,576        | 2019 EHBS                            |
| 2020 | $21,342        | 2020 EHBS                            |
| 2024 | $25,572        | 2024 EHBS                            |
| 2025 | $26,993        | 2025 EHBS                            |

The 1988 value ($2,200) is the HIAA Employer Coverage Survey baseline KFF
references as the historical anchor. 1989–1998 values are geometric
interpolations between the 1988 HIAA baseline and the 1999 KFF launch
(KFF explicitly notes "data not available for all intervening years").
KPMG surveys ran 1991–1998 but covered only large firms in 1991/1992/1994/1997,
which would bias up small-firm-inclusive trend; we use the geometric
interpolation rather than KPMG large-firm-only as a more conservative choice.

## Interactive graphing tool

For an authoritative one-stop check of any single year's full value:
<https://www.kff.org/health-costs/premiums-worker-contributions-among-workers-covered-by-employer-sponsored-coverage/>

That page embeds an interactive chart whose data dropdown will give you the
exact published value for any year from 1999 forward.
