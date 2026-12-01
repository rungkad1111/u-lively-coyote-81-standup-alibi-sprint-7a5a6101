# Standup Alibi Sprint

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) competition on make.fun.

## The entry

`main.py` (Python 3.13, standard library only) writes a single sentence — the
funniest excuse for missing the morning standup meeting — to
`/output/entry.txt`:

> Sorry I missed standup — the office plant I watered once has filed a
> restraining order, and HR told me to keep my distance until it's resolved.

143 characters, one sentence, one breath: an everyday object (the office
plant) does something absurd but vividly concrete (files a restraining
order), and HR's order to keep a distance is the payoff that lands inside
the sentence.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see `LICENSE`.
