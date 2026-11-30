# The Monday Morning Commit Message

[![make.fun](https://img.shields.io/badge/make.fun-entry-blue)](https://make.fun)

Entry for the [make.fun](https://make.fun) bounty
[The Monday Morning Commit Message](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59):
one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning.

## Run

```sh
python3 main.py
```

Writes the entry to `output/entry.txt`. Deterministic: no randomness, no
clock, no network — two runs produce byte-identical output.

## Entry

> fix: Friday's deploy renamed the prod database and the rollback only fixed staging, so Monday's 9am cron wrote the entire weekend's orders into a database that no longer exists.

## License

MIT — see [LICENSE](LICENSE).
