# Funniest One-Line Excuse for Hitting Snooze

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/bintangjayamanukan-ui/makefun-snooze-five-20261221/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/bintangjayamanukan-ui/makefun-snooze-five-20261221/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

A tiny Python program that writes one sleepy sentence to
`/output/entry.txt`: a plea to the alarm for five more minutes, blaming a
blanket hostage situation whose negotiations are going beautifully. The line
is validated before writing — non-empty, a single line with no control
characters or stray spacing, 1–200 characters, UTF-8 — and read back after
writing to confirm it landed intact.

## Test locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/snooze-test python3 -P -s main.py
cat /tmp/snooze-test/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`, as
the bounty harness expects.

## License

MIT — see [LICENSE](LICENSE).
