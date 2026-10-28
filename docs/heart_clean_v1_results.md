# HEART clean_v1 results

Rules SHA-256: `bafc8c1d87cd18f4b9d12e6c28d88239513f61b1df2273eb1649efaacbd091d1`.

## Waterfall

| Rule | Removed in order | Removed alone | Rows remaining |
| --- | ---: | ---: | ---: |
| R1 | 0 | 0 | 70000 |
| R2 | 24 | 24 | 69976 |
| R3 | 229 | 229 | 69747 |
| R4 | 1017 | 1034 | 68730 |
| R5 | 88 | 1236 | 68642 |
| R6 | 50 | 53 | 68592 |
| R7 | 6 | 7 | 68586 |
| R8 | 25 | 74 | 68561 |

Final cleaned set: 68,561 rows; 34,641 negative (50.53%) and 33,920 positive (49.47%).

## Split definitions

`raw_raw` trains and tests on raw rows. `clean_clean` trains and tests on rows surviving R1-R8. `clean_rawtest` trains on cleaned training rows and uses the raw held-out groups, including rows removed by cleaning.

The saved group assignment has zero shared predictor combinations between its
raw train and test partitions. It contains 55,999 raw training rows and 14,001
raw test rows; after R1--R8, the same group assignment leaves 54,820 cleaned
training rows and 13,741 cleaned test rows.

The complete comparison table is in the `Effect of data cleaning` section of
`docs/final_report.md`. Canonical values use the earliest completed row for
each logical configuration and threshold. Terminal-session interruptions
produced duplicate append-only records for some run keys; those later records
are retained for audit and are not used as canonical results.
