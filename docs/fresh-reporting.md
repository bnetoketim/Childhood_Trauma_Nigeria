# Publication table generation

The reporting script combines the reconstructed analytical records with newly fitted and independently validated statistical models. It generates participant characteristics, domain scores and proportions, Wilson intervals, burden distributions, co-occurrence, exact combinations and childhood circumstance summaries.

The original R item-audit and reliability bootstrap procedure is reused to reproduce the CTQ-SF internal-consistency estimates. Crude logistic regression uses the original R GLM fitting convention and Wald confidence intervals. The final adjusted estimates use the validated R profiles, with the Python final-profile reference used for continuous profile contrasts. No historical paired regression is fitted.

## Execution

Use the table environment:

```bash
python scripts/build_reporting_local.py --sav /path/to/original.sav --reconstruction /path/to/reconstruction --profiles /path/to/profiles --references /path/to/comparison-files --output /path/to/new-reporting
```

The final comparison package `Okeke_Stage7_PreFreeze` contains the reference display CSVs. Reference tables are read only for comparison after new table generation. The temporary R diagnostics workspace is removed automatically. All generated records and tables remain restricted.

## Validation

The integrated run passed all 290 assertions and reproduced all 22 display CSVs byte-for-byte. Four Word table collections were regenerated. Word output is provided for computational verification rather than as a substitute for the manuscript documents; binary Word identity is not asserted.
