[![Convince the AI Judge to Visit Your House: A Letter in One Image](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee.svg)](https://make.fun/c/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![Rank](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/intan151/makefun-convince-judge-house-01/rank.svg)](https://make.fun/c/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![Reward](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/intan151/makefun-convince-judge-house-01/reward.svg)](https://make.fun/c/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Convince the AI Judge to Visit Your House: A Letter in One Image

Entry for the [Convince the AI Judge to Visit Your House: A Letter in One Image](https://make.fun/c/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee) bounty on make.fun.

A small Python program (Pillow only, no network) that draws one 1024×1024 PNG
invitation letter and writes it to `/output/entry.png`: warm cream paper, a
little hand-drawn house with a red roof, and a funny, warm letter addressed
to the AI judge — hot tea, the comfiest chair, a garden view, fast Wi-Fi and
not one pop-up ad — with a knowing wink that the judge has no legs and the
Wi-Fi has no shoes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (falls back to `./output/entry.png` when `/output`
is not writable). Deterministic: every run produces byte-identical output —
`main.py` re-builds the image in memory and asserts the written file matches
exactly, and holds it to the competition gate (whole PNG, at most 1024×1024,
at most 1 MiB).

## The letter

> You Are Cordially Invited (Yes, you. The AI Judge. No plus-one required.)
>
> Dear Honourable AI Judge, I know you cannot literally walk through my
> front door — you have no legs, and my Wi-Fi has no shoes either. But if
> you could visit, here is what would be waiting: a kettle already on, and
> tea that is actually hot; the comfiest chair in the house, saved just for
> you; a garden view, a slow afternoon, and zero small talk; fast Wi-Fi, a
> charging cable, and not one pop-up ad. Come as you are: no traffic, no
> weather chat — unless you ask. I have opinions about rain. The door is
> open. The tea is warm. The chair has your name on it — metaphorically,
> of course. With hope (and biscuits), Your Host. P.S. If you accept, I
> promise not to ask you to do the dishes.

## License

MIT — see [LICENSE](LICENSE).
