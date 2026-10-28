# HEART cleaning rules v1

Version: `clean_v1`. These rules were fixed before the HEART cleaning evaluation. They are applied in the listed order to a copy of the raw cardiovascular source.

1. **R1** drop rows with missing values in any of the 12 columns
2. **R2** drop exact duplicate rows (all 12 columns, ignoring the id column)
3. **R3** systolic (`ap_hi`) must satisfy `70 <= ap_hi <= 250`
4. **R4** diastolic (`ap_lo`) must satisfy `40 <= ap_lo <= 150`
5. **R5** `ap_hi` must be greater than `ap_lo`
6. **R6** height must satisfy `120 <= height <= 220 cm`
7. **R7** weight must satisfy `30 <= weight <= 200 kg`
8. **R8** BMI (`weight / (height/100)^2`) must satisfy `12 <= BMI <= 60`

No percentile-based cut-offs are part of `clean_v1`. A future percentile-trimming experiment must use a separately versioned `clean_pct_v1` protocol whose limits are fit on the training split only.
