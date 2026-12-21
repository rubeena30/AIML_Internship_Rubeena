# Cleaning report
Rows before: 395. Rows after: 395. Columns: 33.

The original file has no missing values, duplicates or out-of-range values, so no value was changed.

Decisions (tested on a corrupted copy in Task 02):
- Exact duplicate rows are removed.
- Impossible values become NaN and are imputed.
- Numbers use the median (lower error than KNN); text uses the mode.
- High absences are kept because they can be real; capping is optional.
- The 38 students with G3 = 0 are kept.
