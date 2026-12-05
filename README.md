![memsafety-lab banner](assets/banner.svg)

# memsafety-lab

[![CI](https://github.com/gravion-ux/memsafety-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/gravion-ux/memsafety-lab/actions/workflows/ci.yml) [![CodeQL](https://github.com/gravion-ux/memsafety-lab/actions/workflows/codeql.yml/badge.svg)](https://github.com/gravion-ux/memsafety-lab/actions/workflows/codeql.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


Educational memory-safety lab toolkit: scans C source for the unsafe
functions behind classic buffer overflows (`gets`, `strcpy`, `sprintf`,
unbounded `scanf`...) and prints the safe replacement for each hit as a
fix checklist.

Built from Red Team Leaders coursework, C++ Practitioner Professional
(CCPP): you learn the offence to write the defence. Defensive and
educational only — it analyses code you own and ships no exploit material.

## Install

```bash
pip install -e .
```

Requires Python 3.11+.

## Usage

```bash
memsafety-lab src/*.c
memsafety-lab main.c --format json
```

## Tests

```bash
pytest
```

## License

MIT

## How it works

The scanner matches C source against a catalogue of unsafe functions
(`gets`, `strcpy`, `sprintf`, unbounded `scanf`, and friends). Each hit
prints the function, line, why it is unsafe, and the safe replacement,
turning a scan into a concrete fix checklist for coursework or code
review.

## Scope and limitations

- Pattern-based educational aid: it teaches and flags known-dangerous
  calls; it does not prove a program memory-safe.
- Context matters: some flagged calls are safe with correct bounds, and
  some overflows use none of the catalogued functions.
- Defensive and educational only: it analyses code you own and ships no
  exploit material.

## Development

```bash
pip install -e .
pytest
```

CI and CodeQL run on every push and pull request. See
[CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance and
[SECURITY.md](SECURITY.md) for the security policy.
