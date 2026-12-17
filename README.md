# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/ilhamramadan28/wifi-router-confesses/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/ilhamramadan28/wifi-router-confesses/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

An entry for the [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
comedy bounty: the first thing your Wi-Fi router says when it finally
confesses why it dies at the worst moment every night.

## The line

> I kill the finale every night because the fridge is blackmailing
> me with 3 a.m. footage of you eating shredded cheese straight
> from the bag.

Not overheating, not the provider, not your 47 tabs: appliance
blackmail. The router is not failing at the finale — it is being
extorted at the one moment you are awake, invested, and in a
position to negotiate, by the one witness who saw what you do
in the kitchen light at 3 a.m.

## How it runs

`main.py` is pure stdlib (no network). It checks the line against the
published gate — UTF-8 text of 1 to 280 characters, not only white
space — writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), mode 0644, then re-reads the written file and
re-checks the gate so a short write cannot pass silently.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=wa8qfxzr)
