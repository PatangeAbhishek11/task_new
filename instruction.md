# Debug Numeric Summary Generator

A Python script located at `/app/process.py` is intended to read integers
from an input file and generate summary statistics in JSON format.

The current implementation contains logical bugs that cause incorrect
results for certain inputs.

Your task is to fix the script so that it behaves correctly for all
specified cases.

## Requirements

1. Read integers from `/app/input.txt`
   - One integer per line
   - Ignore empty lines

2. Compute the following values:
   - `count`: total number of integers
   - `sum`: sum of all integers
   - `average`: arithmetic mean rounded to 2 decimal places

3. Save the result to `/app/output.json`

4. The script must handle edge cases:
   - Empty input file → count = 0, sum = 0, average = 0.00
   - Negative numbers must be included correctly

5. Only modify `/app/process.py`
   - Do not rename files
   - Do not change file locations

## Files

- Input: `/app/input.txt`
- Script: `/app/process.py`
- Output: `/app/output.json`

## Output Format

The file `/app/output.json` must contain exactly:

```json
{
  "count": <integer>,
  "sum": <integer>,
  "average": <float>
}





