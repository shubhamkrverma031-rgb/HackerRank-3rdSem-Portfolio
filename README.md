# HackerRank 3rd Semester Portfolio

This repository contains Python solutions to five mandatory HackerRank problems for the 3rd Semester portfolio activity.

## Submission Report

- [Download the two-page PDF report](HackerRank-3rdSem-Portfolio-Report.pdf)

## HackerRank Profile

- [Shubham Kumar — HackerRank Profile](https://www.hackerrank.com/shubhamkrverma031-rgb)

## Repository Structure

| Problem | Source | Time | Space |
|---|---|---|---|
| [Diagonal Difference](Diagonal-Difference/solution.py) | Python | O(n) | O(1) |
| [Dynamic Array](Dynamic-Array/solution.py) | Python | O(n + q) | O(n) |
| [Time Conversion](Time-Conversion/solution.py) | Python | O(1) | O(1) |
| [Compare the Triplets](Compare-the-Triplets/solution.py) | Python | O(1) | O(1) |
| [Sparse Arrays](Sparse-Arrays/solution.py) | Python | O(n + q) | O(n) |

## Complexity Analysis

- **Diagonal Difference:** traverses each row/column pair once across the n diagonal positions.
- **Dynamic Array:** processes each query once; nested sequences store O(n) total elements.
- **Time Conversion:** fixed-length string parsing and formatting take constant time.
- **Compare the Triplets:** fixed array of three elements, so the loop is constant.
- **Sparse Arrays:** one pass builds the frequency map and one pass answers all queries.

## Accepted Submissions

Add screenshots under `evidence/accepted-submissions/` using these names:

- `diagonal-difference.png`
- `dynamic-array.png`
- `time-conversion.png`
- `compare-the-triplets.png`
- `sparse-arrays.png`

## Skill Badges

Badge status: **3-Star HackerRank badge earned** (Shubham Kumar, `R25EF259`).

Upload the original 3-Star badge screenshot to `evidence/badges/problem-solving.png`.

## Running Locally

```bash
python3 Diagonal-Difference/solution.py
python3 Dynamic-Array/solution.py
python3 Time-Conversion/solution.py
python3 Compare-the-Triplets/solution.py
python3 Sparse-Arrays/solution.py
```
