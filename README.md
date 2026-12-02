# Homework 8-2: Array Maximum

Find the maximum value in a nonempty integer array using a loop.

- `ArrayMax.spec.dfy`: method signature and specification.
- `ArrayMax.dfy`: verified implementation.
- `critique.txt`: specification critique.
- `WeakArrayMax.dfy`: a wrong implementation that passes a weaker specification.
- `live_repair_log.txt`: online repair-loop output.
- `live_attempts/reply1.txt`: the model response.

## Run

Install Dafny 4.11.0 and put `dafny` on your PATH:

```sh
dafny verify ArrayMax.dfy
dafny verify WeakArrayMax.dfy
```

Both files verify with `2 verified, 0 errors`.

The online repair loop used the signed-in Claude CLI and passed in one round:

```sh
python3 live_claude.py --spec ArrayMax.spec.dfy --dafny dafny
```

`repair_loop.py` is the unchanged course script. `live_claude.py` connects it to Claude; the specification, forbidden-construct checks, and Dafny verification remain in the course script.

The original OpenRouter command also works with the `openai` Python package and `OPENROUTER_API_KEY` configured:

```sh
python3 repair_loop.py --spec ArrayMax.spec.dfy --model openrouter/auto
```
