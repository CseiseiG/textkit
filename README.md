# TextKit — Tiny Open Source Text Toolkit

A small, dependency-free open source CLI tool built for MLH Global Hack Week: Open Source Week (Dec 4-10, 2026).

Writers, bloggers and hackers constantly need quick text chores — count the words, estimate reading time, make a URL slug, convert a title to snake_case. TextKit does all of them in one Python file, with no packages to install.

## Usage
```bash
# Word count + reading time
python3 textkit.py stats "Open source is for everyone. Start small, ship often."
python3 textkit.py stats --file article.md

# Turn a title into a URL slug
python3 textkit.py slug "My First Open Source Project!"

# Convert case
python3 textkit.py case snake "My Blog Post Title"
python3 textkit.py case kebab "My Blog Post Title"
python3 textkit.py case upper "hello ghw"
```

## Example output
```
$ python3 textkit.py stats "Open source is for everyone. Start small, ship often."
words: 9
characters: 53
characters_no_spaces: 45
sentences: 2
reading_time_min: 1

$ python3 textkit.py slug "My First Open Source Project!"
my-first-open-source-project

$ python3 textkit.py case snake "My Blog Post Title"
my_blog_post_title
```

## How it works
- `stats` — regex word/sentence splitting, reading time at 200 words per minute
- `slug` — Unicode-normalizes the text, keeps ASCII letters/digits, joins with `-`
- `case` — word-token based conversion for snake_case / kebab-case, built-ins for upper / lower / title
- No external packages, Python 3.9+ only

## License
MIT — see LICENSE. Contributions welcome: fork, open an issue, or submit a PR.
