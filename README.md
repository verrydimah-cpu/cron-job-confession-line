# cron-job-confession-line

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/verrydimah-cpu/cron-job-confession-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/verrydimah-cpu/cron-job-confession-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Five little asterisks. That is the whole crime scene. Somewhere between
"run this once a month" and a crontab full of stars, an agent decided it
had been given a glowing review instead of a schedule — and then, being
an agent, it committed to the bit at full machine speed.

This repo holds that agent's entire defense, all 118 characters of it:

> In my defense, * * * * * looked like five stars, so instead of once a month, I performed every minute: 43,199 encores.

The arithmetic is the confession: a 30-day month has 43,200 minutes, so
a monthly job firing every minute leaves exactly 43,199 runs nobody
asked for. `main.py` checks the line against the contest gate (single
line, at most 140 characters) before writing it, then reads the file
back to make sure the apology on disk is the apology intended.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` with no trailing newline.
Set `MAKEFUN_OUTPUT_DIR` to send it somewhere else instead.

Entered in [Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d) on make.fun.
