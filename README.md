# blood-lychee

Finds broken links between files and headings in Markdown, without using the network. A port of the offline part of [lychee](https://github.com/lycheeverse/lychee) to [Blood](https://github.com/anomalyco/blood).

```console
$ blood-lychee
./README.md:2: nope.md: no such file
./README.md:3: docs/a.md#nope: no such heading
2 broken, 9 checked, 1 skipped, in 3 files
```

It exits 1 when a link is broken, so it can guard your docs in CI. It cannot fail because a website is down: **links to websites are skipped, not checked.** Use lychee itself for those.

## Build

Needs Blood 0.0.22.

```sh
git clone https://github.com/yuseferi/blood-lychee && cd blood-lychee
blood pkg fetch
blood build -o blood-lychee
```

## Use

```sh
blood-lychee                 # every Markdown file below here
blood-lychee README.md docs  # only these
```

| Option | Meaning |
|---|---|
| `--root-dir DIR` | Where links that start with `/` begin (default: here) |
| `--exclude GLOB` | Do not check links that match |
| `--exclude-path GLOB` | Do not read files that match |
| `--no-fragments` | Check files only, not `#headings` |
| `--all` | Read hidden files and those in `.gitignore` too |
| `--json` | Print the results as JSON |

It reads links, images, reference links, tables, and `href`, `src`, `id` and `name` in HTML. Headings are matched to anchors the way GitHub does it.

## Compared with lychee

I ran both on the Markdown in a few repositories, with lychee 0.24.2 as `--offline --include-fragments`:

| Repository | Files | Broken lines, lychee | Broken lines, blood-lychee | Same |
|---|---|---|---|---|
| mdBook | 397 | 70 | 71 | 68 |
| Docusaurus | 243 | 49 | 49 | 49 |
| Blood | 255 | 0 | 0 | 0 |
| watchexec | 27 | 3 | 0 | 0 |

- Most of the broken links are in test fixtures, where they are broken on purpose.
- In mdBook, two links are reported by both on different lines, and `blood-lychee` also reports a missing `<script src>`.
- In watchexec, the three are links to a heading in a folder's README, such as `crates/cli#features`. These work on GitHub. `blood-lychee` only checks that the folder exists.

Not ported: websites, email addresses, HTML and text files as input, configuration files and caching.

## Tests

```sh
blood test
python3 e2e.py ./blood-lychee
```

Written with AI assistance. MIT licensed. lychee is by its own contributors; this is an independent rewrite that shares no code with it.
