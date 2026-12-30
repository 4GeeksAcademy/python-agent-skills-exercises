---
name: sponsor-report
description: Useful for sponsors.
---

Write the monthly report of one sponsor.

Input: the name of the sponsor and the month, from the request, and `data/plays.csv`, with one line for each time that an ad was played.

1. Count how many times each ad of that sponsor was played.
2. Write the three programmes with more plays.

Output: `reports/<sponsor>-<month>.md`, with a table and one sentence.

Acceptance criteria: the total of the table is the same as the number of lines of the sponsor in `data/plays.csv`.

If the sponsor isn't in the file, stop and show the names that are there.
