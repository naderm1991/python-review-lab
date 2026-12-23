# Review 03: compare two answers (A/B)

**Time limit:** 30 minutes · **No AI** until your verdict is written.

This is the most common Alignerr-style task: a user asked for code, two AI answers were given, and you must pick the better one and explain why.

## The user's prompt

> Write a Python function `merge_intervals(intervals)` that takes a list of `[start, end]` pairs and returns the merged intervals, sorted by start.
> - Intervals that overlap or touch (for example `[1, 3]` and `[3, 5]`) must be merged into one.
> - **Do not change the input list.** The caller keeps using it afterwards.

The two answers are `answer_a.py` and `answer_b.py`.

## Your task

1. Rate each answer from 1 to 5 on: **instructions followed**, **correctness**, **readability**.
2. Pick the better answer. Order of importance: instructions → correctness → readability.
3. Prove every claim by running it (`python3 -i answer_a.py`, then call the function).
4. Write the verdict in `my-reviews/03-ab-merge-intervals.md` using the template in the checklist.

Hint: don't let a nicer-looking answer decide for you. Check every line of the prompt against both answers.
