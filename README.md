# Shop week time zone bug

The shop groups orders by ISO week in its local calendar. The buggy code uses
the UTC date. The test places an order at `2026-12-06 22:30:00 UTC`, late on a
Sunday. In Jerusalem and Tokyo it is already Monday of week 50. In UTC and
New York it is still Sunday of week 49.

## Run the reproduction test

From the repository root, use Python 3.10 or later in a shell on a system with
IANA time zone data. The test uses only the Python standard library.

```sh
python3 -m unittest tests.test_week -v
TZ=Asia/Tokyo python3 -m unittest tests.test_week -v
```

The first command uses your process's local time zone. The second runs the same
test in Tokyo and fails with `49 != 50` on the buggy revision.

| `TZ` | Expected local week | Buggy revision | After the fix |
| --- | ---: | --- | --- |
| `Asia/Jerusalem` | 50 | Fail | Pass |
| `Asia/Tokyo` | 50 | Fail | Pass |
| `UTC` | 49 | Pass | Pass |
| `America/New_York` | 49 | Pass | Pass |

## Become a witness

1. Connect the Corroborate MCP server to Claude Code or Codex using the endpoint
   and setup steps on the Corroborate admin page in Jira.
2. Install the `corroborate-witness` skill from
   <https://github.com/Wertyk/corroborate-skill> using its setup instructions.
3. Open this demo in your agent and provide the Jira issue key for the open case.
   Ask the agent to use the skill to run `python3 -m unittest tests.test_week -v`
   in this checkout and submit the result with your environment fingerprint.

## Retest the fix

Use the `fix/local-week` branch of the published repository, or apply the included
patch from the root of your demo checkout.

```sh
patch -p1 < fix/local-week.patch
```

When a retest is requested in Jira, ask your agent to run the reproduction test
on the fixed checkout with the same time zone and submit the result to the same case.

## License

[Apache License 2.0](LICENSE)
