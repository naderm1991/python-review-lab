# Review 02: access-log summary

**Time limit:** 40 minutes · **No AI** until your review is written.

`log_summary.py` reads an access log and reports, per URL path: request count, error rate and p95 latency. The docstring at the top is the **spec**. Review the code against it.

```bash
cd review/02-log-summary
python3 log_summary.py access.log
```

## Your task

1. Read the docstring first and write down, in your own words, what the output must be.
2. Follow the 7 steps in [CHECKLIST.md](../../CHECKLIST.md).
3. Make your own small log files to prove each bug (`printf '...' > test.log`). Think about real log files, not only the sample.
4. For the p95 check, work one example by hand (for example n = 20) and compare it with what the code returns.
5. Write your review in `my-reviews/02-log-summary.md`.

Hint: there are spec mismatches, crashes on real-world input, and one resource problem.
