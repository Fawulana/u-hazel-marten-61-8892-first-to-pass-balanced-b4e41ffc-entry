# Balanced brackets checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Fawulana/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-entry/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Fawulana/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-entry/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

For each line of the input file, the program writes `true` if the line's
brackets `()[]{}` are balanced and properly nested, and `false` otherwise.
All other characters are ignored, lines end only at LF, and an empty line
is balanced.

The implementation scans raw bytes: `bytes.translate` first deletes every
byte that is not a bracket or LF (so UTF-8 text, BOMs, emoji and look-alike
brackets vanish at C speed), then an iterative stack of expected closers
checks nesting per line, handling arbitrarily deep nests without recursion.

## Run

The grader places one file at `/input/<id>.in`; the program writes
`/output/<id>.out`, one `true`/`false` line per input line:

```sh
python3 -P -s main.py
```

Python 3.13, standard library only, no arguments, no network.
