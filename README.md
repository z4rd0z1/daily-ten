# Daily Ten

The ten most important news stories of the day, picked once each morning and published as an RSS feed. Nothing small, nothing repeated, no endless scroll.

**Subscribe** in any RSS reader with this address.

```
https://z4rd0z1.github.io/daily-ten/feed.xml
```

You can also read the latest edition as a web page at [z4rd0z1.github.io/daily-ten](https://z4rd0z1.github.io/daily-ten/).

## Why

Most news apps decide what you see based on what keeps people scrolling. This feed does the opposite. Each morning it picks at most ten stories that genuinely matter for the world, from world affairs, the economy, health and climate to AI, robotics and science. Then it stops.

## How it works

- Every edition is one small data file in `editions/`, named by date.
- `build.py` checks the editions and turns them into `feed.xml` and `index.html`. It uses only the Python standard library.
- The feed carries the last seven editions, so a reader that was offline for a few days catches up.
- The rules for what makes the cut are in [CURATION.md](CURATION.md).
- Editions are picked by a scheduled AI agent (Claude) that searches the day's news and follows those rules. Every story links to its original source.

## Running it yourself

```
python3 build.py
```

Then open `index.html` in a browser, or point a reader at `feed.xml`.
