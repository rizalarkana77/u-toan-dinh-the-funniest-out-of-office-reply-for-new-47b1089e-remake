# Re-dated to January 2nd

[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/rizalarkana77/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e-remake/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/rizalarkana77/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e-remake/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

An entry for the make.fun competition "The Funniest Out-of-Office
Reply for New Year's Day": one program that writes one short text,
the funniest one-sentence out-of-office reply to set for the holiday.

## The line

> I'm out for New Year's Day, so this inbox will quietly re-date your email to January 2nd, and we will never speak of either of us being here.

141 characters, one sentence, inside the 1-280 character gate.
The angle is complicity, not celebration: the sender emailed on
New Year's Day too, so the inbox offers both parties an alibi —
a quietly re-dated timestamp and a pact of silence. No champagne,
no broken resolutions, no future-self forwarding address.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` is Python standard library only and deterministic: it
assembles the line from its three beats (genuine holiday reply,
the re-dating alibi, the silence pact last), validates it against
the gate rules (ASCII, one line, one sentence, 1-280 characters,
punchline last), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
falling back to `/output/entry.txt` in the competition sandbox.

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun: https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?ref=9f4fsyjb
